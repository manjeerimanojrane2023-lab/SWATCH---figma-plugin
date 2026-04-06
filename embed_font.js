
const fs = require('fs');

const fontPath = 'Array-Regular.otf';
const htmlPath = 'ui.html';

try {
    // Read font file
    const fontData = fs.readFileSync(fontPath);
    const base64Font = fontData.toString('base64');

    // Create @font-face rule
    const fontFaceCss = `
        @font-face {
            font-family: 'Array';
            src: url(data:font/otf;base64,${base64Font}) format('opentype');
            font-weight: normal;
            font-style: normal;
        }
    `;

    // Read HTML file
    let htmlContent = fs.readFileSync(htmlPath, 'utf8');

    // Insert @font-face at the beginning of the <style> block
    if (htmlContent.includes('<style>')) {
        const parts = htmlContent.split('<style>');
        // Reassemble: everything before style + <style> + fontFace + rest
        let newHtmlContent = parts[0] + '<style>' + fontFaceCss + parts.slice(1).join('<style>');

        // Replace Orbitron with Array
        // We need to be careful with string replacement. 
        // The current CSS has: font-family: 'Orbitron', 'Courier New', monospace;
        newHtmlContent = newHtmlContent.replace(
            /font-family:\s*'Orbitron',\s*'Courier New',\s*monospace;/g,
            "font-family: 'Array', sans-serif;"
        );

        fs.writeFileSync(htmlPath, newHtmlContent, 'utf8');
        console.log("Successfully embedded font and updated CSS.");
    } else {
        console.log("Could not find <style> tag in ui.html");
    }

} catch (err) {
    console.error("Error:", err);
}
