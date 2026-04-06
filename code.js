// Smart Variant Figma Plugin - Backend Code
var __awaiter = (this && this.__awaiter) || function (thisArg, _arguments, P, generator) {
    function adopt(value) { return value instanceof P ? value : new P(function (resolve) { resolve(value); }); }
    return new (P || (P = Promise))(function (resolve, reject) {
        function fulfilled(value) { try { step(generator.next(value)); } catch (e) { reject(e); } }
        function rejected(value) { try { step(generator["throw"](value)); } catch (e) { reject(e); } }
        function step(result) { result.done ? resolve(result.value) : adopt(result.value).then(fulfilled, rejected); }
        step((generator = generator.apply(thisArg, _arguments || [])).next());
    });
};
figma.showUI(__html__, { width: 800, height: 600 });
let currentFrame = null;
let allVariants = [];
// Helper to scan frame and send layers
function sendSelectionInfo() {
    const selection = figma.currentPage.selection;
    if (selection.length === 1 && selection[0].type === 'FRAME') {
        currentFrame = selection[0];
        const layers = [];
        // Recursive function or just direct children? Design implies simple list. 
        // Let's do direct children for now as per previous logic.
        currentFrame.children.forEach(child => {
            // Check if layer has gradient fills
            let hasGradient = false;
            if ('fills' in child) {
                const fills = child.fills;
                hasGradient = fills.some(fill => fill.type === 'GRADIENT_LINEAR' ||
                    fill.type === 'GRADIENT_RADIAL' ||
                    fill.type === 'GRADIENT_ANGULAR' ||
                    fill.type === 'GRADIENT_DIAMOND');
            }
            layers.push({
                id: child.id,
                name: child.name,
                type: child.type,
                selected: true,
                hasGradient: hasGradient
            });
        });
        figma.ui.postMessage({
            type: 'load-layers',
            layers: layers
        });
    }
    else {
        // Optional: Send empty state
        figma.ui.postMessage({ type: 'load-layers', layers: [] });
    }
}
// Helper for Hex to RGB
function hexToRgb(hex) {
    const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
    return result ? {
        r: parseInt(result[1], 16) / 255,
        g: parseInt(result[2], 16) / 255,
        b: parseInt(result[3], 16) / 255
    } : { r: 0, g: 0, b: 0 };
}
// Listen for selection changes
figma.on('selectionchange', () => {
    sendSelectionInfo();
});
figma.ui.onmessage = (msg) => __awaiter(this, void 0, void 0, function* () {
    if (msg.type === 'get-layers') {
        sendSelectionInfo();
    }
    if (msg.type === 'generate-variants') {
        if (!currentFrame) {
            figma.notify("Please select a Frame first");
            figma.ui.postMessage({ type: 'error', message: "No frame selected" });
            return;
        }
        try {
            figma.notify("Generating variants...", { timeout: 1000 });
            const { layers, colors, startIndex = 0, distributeGradient = false } = msg;
            const palette = colors.map((c) => hexToRgb(c));
            // Generate color permutations
            const variantsResult = yield generateVariants(currentFrame, layers, palette, startIndex, distributeGradient);
            // Append to existing if loading more, or reset
            if (startIndex === 0) {
                allVariants = variantsResult.variants;
            }
            else {
                allVariants = [...allVariants, ...variantsResult.variants];
            }
            figma.ui.postMessage({
                type: 'generated-variants',
                variants: variantsResult.variants.map(v => ({
                    colors: v.colors.map(c => rgbToHex(c)),
                    previewSvg: v.svgPreview,
                })),
                isNewGeneraton: startIndex === 0,
                hasMore: variantsResult.hasMore,
                totalPossible: variantsResult.totalPossible
            });
            figma.notify("Variants generated!");
        }
        catch (error) {
            console.error(error);
            figma.notify("Error generating variants");
        }
    }
    if (msg.type === 'paste-variant') {
        if (!currentFrame)
            return;
        const { variant, palette, distributeGradient = false } = msg;
        const matchingVariant = allVariants.find(v => v.svgPreview === variant.previewSvg);
        if (matchingVariant) {
            const newFrame = currentFrame.clone();
            newFrame.x = currentFrame.x + currentFrame.width + 50;
            newFrame.name = `${currentFrame.name} - Variant`;
            // Convert hex palette to RGB
            const rgbPalette = palette ? palette.map((c) => hexToRgb(c)) : [];
            // Calculate layerStopCounts for gradient distribution
            const layerStopCounts = [];
            matchingVariant.selectedIndices.forEach(layerIndex => {
                const child = newFrame.children[layerIndex];
                let stopCount = 1;
                if (distributeGradient && 'fills' in child) {
                    const fills = child.fills;
                    if (fills.length > 0 && (fills[0].type === 'GRADIENT_LINEAR' ||
                        fills[0].type === 'GRADIENT_RADIAL' ||
                        fills[0].type === 'GRADIENT_ANGULAR' ||
                        fills[0].type === 'GRADIENT_DIAMOND')) {
                        const gradientFill = fills[0];
                        stopCount = gradientFill.gradientStops.length;
                    }
                }
                layerStopCounts.push(stopCount);
            });
            applyColorsToFrame(newFrame, matchingVariant, rgbPalette, distributeGradient, layerStopCounts);
            figma.currentPage.selection = [newFrame];
            figma.viewport.scrollAndZoomIntoView([newFrame]);
            figma.notify("Variant pasted!");
        }
    }
});
function rgbToHex(c) {
    const toHex = (n) => {
        const hex = Math.round(n * 255).toString(16);
        return hex.length === 1 ? "0" + hex : hex;
    };
    return "#" + toHex(c.r) + toHex(c.g) + toHex(c.b);
}
function generateVariants(frame_1, selectedLayerIds_1, palette_1) {
    return __awaiter(this, arguments, void 0, function* (frame, selectedLayerIds, palette, startIndex = 0, distributeGradient = false) {
        const variants = [];
        // Convert selected layer IDs to indices
        const selectedIndices = [];
        frame.children.forEach((child, index) => {
            if (selectedLayerIds.includes(child.id)) {
                selectedIndices.push(index);
            }
        });
        // Calculate total color positions
        // When distributeGradient is ON, count gradient stops as separate positions
        let totalColorPositions = 0;
        const layerStopCounts = []; // Track how many stops each selected layer has
        selectedIndices.forEach(layerIndex => {
            const child = frame.children[layerIndex];
            let stopCount = 1; // Default: treat as single color position
            if (distributeGradient && 'fills' in child) {
                const fills = child.fills;
                if (fills.length > 0 && (fills[0].type === 'GRADIENT_LINEAR' ||
                    fills[0].type === 'GRADIENT_RADIAL' ||
                    fills[0].type === 'GRADIENT_ANGULAR' ||
                    fills[0].type === 'GRADIENT_DIAMOND')) {
                    const gradientFill = fills[0];
                    stopCount = gradientFill.gradientStops.length;
                }
            }
            layerStopCounts.push(stopCount);
            totalColorPositions += stopCount;
        });
        // Calculate total possible variants based on color positions
        const totalPossible = Math.pow(palette.length, totalColorPositions);
        const BATCH_SIZE = 12;
        // Generate this batch of permutations
        const endIndex = Math.min(startIndex + BATCH_SIZE, totalPossible);
        const permutations = generateColorPermutationsBatch(totalColorPositions, palette, startIndex, endIndex);
        for (const perm of permutations) {
            // Generate preview without changing text colors
            const preview = yield generateSVGPreview(frame, perm, selectedIndices, palette, distributeGradient, layerStopCounts);
            variants.push({
                colors: perm,
                selectedIndices: selectedIndices,
                textColor: { r: 0, g: 0, b: 0 }, // Placeholder, not used
                svgPreview: preview
            });
        }
        return {
            variants: variants,
            hasMore: endIndex < totalPossible,
            totalPossible: totalPossible
        };
    });
}
function generateColorPermutationsBatch(numLayers, palette, startIndex, endIndex) {
    const permutations = [];
    for (let i = startIndex; i < endIndex; i++) {
        const perm = [];
        let index = i;
        for (let j = 0; j < numLayers; j++) {
            const colorIndex = index % palette.length;
            perm.push(palette[colorIndex]);
            index = Math.floor(index / palette.length);
        }
        permutations.push(perm);
    }
    return permutations;
}
function getContrastTextColor(bgColor) {
    // Calculate relative luminance
    const luminance = 0.299 * bgColor.r + 0.587 * bgColor.g + 0.114 * bgColor.b;
    // Return white for dark backgrounds, black for light backgrounds
    return luminance < 0.5 ? { r: 1, g: 1, b: 1 } : { r: 0, g: 0, b: 0 };
}
function generateSVGPreview(frame_1, colors_1, selectedIndices_1, palette_1) {
    return __awaiter(this, arguments, void 0, function* (frame, colors, selectedIndices, palette, distributeGradient = false, layerStopCounts = []) {
        // Create a temporary clone to apply colors for preview
        const tempFrame = frame.clone();
        tempFrame.name = 'temp_preview';
        // Apply colors to selected layers by index
        let colorOffset = 0; // Track position in the colors array (only used when distributeGradient is ON)
        tempFrame.children.forEach((child, index) => {
            // Find if this index is in our selected indices
            const selectedIdx = selectedIndices.indexOf(index);
            if (selectedIdx !== -1) {
                // Get the color for this layer
                const color = distributeGradient ? colors[colorOffset] : colors[selectedIdx];
                const stopCount = layerStopCounts[selectedIdx] || 1;
                if (color && 'fills' in child) {
                    const fills = JSON.parse(JSON.stringify(child.fills));
                    // Check if layer has fills
                    const hasFills = fills.length > 0 && fills[0].visible !== false;
                    if (hasFills) {
                        // Apply color to fills
                        if (fills[0].type === 'SOLID') {
                            fills[0] = {
                                type: 'SOLID',
                                color: { r: color.r, g: color.g, b: color.b }
                            };
                            child.fills = fills;
                            if (distributeGradient) {
                                colorOffset += stopCount;
                            }
                        }
                        else if (fills[0].type === 'GRADIENT_LINEAR' || fills[0].type === 'GRADIENT_RADIAL' ||
                            fills[0].type === 'GRADIENT_ANGULAR' || fills[0].type === 'GRADIENT_DIAMOND') {
                            const gradientFill = fills[0];
                            if (distributeGradient && stopCount > 1) {
                                // Use colors from the permutation array for each stop
                                const newStops = gradientFill.gradientStops.map((stop, stopIndex) => {
                                    const permColor = colors[colorOffset + stopIndex];
                                    return Object.assign(Object.assign({}, stop), { color: Object.assign(Object.assign({}, permColor), { a: stop.color.a }) });
                                });
                                fills[0] = Object.assign(Object.assign({}, gradientFill), { gradientStops: newStops });
                                colorOffset += stopCount;
                            }
                            else {
                                // Original behavior: all stops get same color
                                const newStops = gradientFill.gradientStops.map((stop) => (Object.assign(Object.assign({}, stop), { color: Object.assign(Object.assign({}, color), { a: stop.color.a }) })));
                                fills[0] = Object.assign(Object.assign({}, gradientFill), { gradientStops: newStops });
                                if (distributeGradient) {
                                    colorOffset += stopCount;
                                }
                            }
                            child.fills = fills;
                        }
                    }
                    else if ('strokes' in child) {
                        // No fill, apply color to strokes/borders instead
                        const strokes = JSON.parse(JSON.stringify(child.strokes));
                        if (strokes.length > 0 && strokes[0].type === 'SOLID') {
                            strokes[0] = {
                                type: 'SOLID',
                                color: { r: color.r, g: color.g, b: color.b }
                            };
                            child.strokes = strokes;
                        }
                        if (distributeGradient) {
                            colorOffset += stopCount;
                        }
                    }
                }
            }
            // DO NOT modify text colors - preserve original text colors from the frame
        });
        // Export as PNG with better quality
        const pngData = yield tempFrame.exportAsync({
            format: 'PNG',
            constraint: { type: 'SCALE', value: 2 }
        });
        // Delete the temporary frame
        tempFrame.remove();
        // Convert Uint8Array to base64 string efficiently
        const base64Chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
        const bytes = new Uint8Array(pngData);
        let base64 = '';
        for (let i = 0; i < bytes.length; i += 3) {
            const a = bytes[i];
            const b = bytes[i + 1] || 0;
            const c = bytes[i + 2] || 0;
            base64 += base64Chars[a >> 2];
            base64 += base64Chars[((a & 3) << 4) | (b >> 4)];
            base64 += i + 1 < bytes.length ? base64Chars[((b & 15) << 2) | (c >> 6)] : '=';
            base64 += i + 2 < bytes.length ? base64Chars[c & 63] : '=';
        }
        // Return as data URL
        return `data:image/png;base64,${base64}`;
    });
}
function applyColorsToFrame(frame, variantData, palette = [], distributeGradient = false, layerStopCounts = []) {
    let colorOffset = 0; // Track position in the colors array (only used when distributeGradient is ON)
    frame.children.forEach((child, index) => {
        // Find if this index is in our selected indices
        const selectedIdx = variantData.selectedIndices.indexOf(index);
        if (selectedIdx !== -1) {
            // Get the color for this layer
            const color = distributeGradient ? variantData.colors[colorOffset] : variantData.colors[selectedIdx];
            const stopCount = layerStopCounts[selectedIdx] || 1;
            if (color && 'fills' in child) {
                const fills = JSON.parse(JSON.stringify(child.fills));
                // Check if layer has fills
                const hasFills = fills.length > 0 && fills[0].visible !== false;
                if (hasFills) {
                    // Apply color to fills
                    if (fills[0].type === 'SOLID') {
                        fills[0] = {
                            type: 'SOLID',
                            color: { r: color.r, g: color.g, b: color.b }
                        };
                        child.fills = fills;
                        if (distributeGradient) {
                            colorOffset += stopCount;
                        }
                    }
                    else if (fills[0].type === 'GRADIENT_LINEAR' || fills[0].type === 'GRADIENT_RADIAL' ||
                        fills[0].type === 'GRADIENT_ANGULAR' || fills[0].type === 'GRADIENT_DIAMOND') {
                        // Map palette colors to gradient stops
                        const gradientFill = fills[0];
                        if (distributeGradient && stopCount > 1) {
                            // Use colors from the permutation array for each stop
                            const newStops = gradientFill.gradientStops.map((stop, stopIndex) => {
                                const permColor = variantData.colors[colorOffset + stopIndex];
                                return Object.assign(Object.assign({}, stop), { color: Object.assign(Object.assign({}, permColor), { a: stop.color.a }) });
                            });
                            fills[0] = Object.assign(Object.assign({}, gradientFill), { gradientStops: newStops });
                            colorOffset += stopCount;
                        }
                        else {
                            // Original behavior: all stops get same color
                            const newStops = gradientFill.gradientStops.map((stop) => (Object.assign(Object.assign({}, stop), { color: Object.assign(Object.assign({}, color), { a: stop.color.a }) })));
                            fills[0] = Object.assign(Object.assign({}, gradientFill), { gradientStops: newStops });
                            if (distributeGradient) {
                                colorOffset += stopCount;
                            }
                        }
                        child.fills = fills;
                    }
                }
                else if ('strokes' in child) {
                    // No fill, apply color to strokes/borders instead
                    const strokes = JSON.parse(JSON.stringify(child.strokes));
                    if (strokes.length > 0 && strokes[0].type === 'SOLID') {
                        strokes[0] = {
                            type: 'SOLID',
                            color: { r: color.r, g: color.g, b: color.b }
                        };
                        child.strokes = strokes;
                    }
                    if (distributeGradient) {
                        colorOffset += stopCount;
                    }
                }
            }
        }
        // DO NOT modify text colors - preserve original text colors from the frame
    });
}
// Initial check on load
sendSelectionInfo();
