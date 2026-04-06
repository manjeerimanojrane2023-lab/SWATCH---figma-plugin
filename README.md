# Smart Variant - Figma Plugin

A Figma plugin that generates color variants of your designs with smart gradient preservation and automatic text contrast adjustment.

## Features

- **Layer Selection**: Choose which layers to modify using an intuitive checklist
- **Color Palette**: Create 3-5 custom colors for your variants
- **Smart Gradient Preservation**: Gradients are intelligently mapped, not converted to solids
- **Auto Text Contrast**: Text color automatically adjusts based on background luminance
- **In-Memory Preview**: Fast preview updates without regenerating everything
- **3-View Architecture**: Clean workflow from setup → grid → detail

## Installation

1. **Build the plugin**:
   ```bash
   cd C:\Users\Manjeeri\.gemini\antigravity\scratch\smart-variant
   npm install
   npm run build
   ```

2. **Import into Figma**:
   - Open Figma Desktop
   - Go to Menu → Plugins → Development → Import plugin from manifest
   - Select the `manifest.json` file from this directory

## How to Use

### Step 1: Setup Screen
1. Select a **Frame** in your Figma canvas
2. Run the plugin (Plugins → Development → Smart Variant)
3. The plugin will display:
   - The name of your selected frame
   - A checklist of all child layers (check the ones you want to modify)
   - Color palette inputs (default 3 colors, expandable to 5)
4. Click **Generate Variants**

### Step 2: Grid Screen
- View generated variants in a 2-column grid
- Each variant shows an SVG preview
- Click **Invert Text** below any preview to toggle text color (instant update)
- Click any variant preview to see it in detail
- Click **Start Over** to return to setup

### Step 3: Detail Screen
- View the selected variant in full size
- Click **Paste to Canvas** to create the variant as a new frame
- Click **Back to Grid** to choose a different variant

## Technical Details

- **UI Size**: 400×600px
- **Max Variants**: 12 (prevents performance issues)
- **Luminance Calculation**: Uses standard relative luminance formula (0.299R + 0.587G + 0.114B)
- **Text Color Logic**: White text for dark backgrounds (luminance < 0.5), black for light

## File Structure

```
smart-variant/
├── manifest.json     # Plugin configuration
├── package.json      # Dependencies
├── tsconfig.json     # TypeScript settings
├── code.ts           # Backend logic
├── ui.html           # Frontend UI (3 views)
└── README.md         # This file
```

## Architecture

**Backend (`code.ts`)**:
- Frame scanning and layer extraction
- Color permutation generation
- Gradient-aware color mapping
- Luminance-based text color calculation
- Canvas creation (paste functionality)

**Frontend (`ui.html`)**:
- View 1: Setup (layer selection + palette)
- View 2: Grid (variant previews + text toggle)
- View 3: Detail (large preview + paste action)

## Notes

- Only works with **Frame** selections
- Gradient fills are preserved with smart color mapping
- Text inversion happens in-memory for instant feedback
- Nothing is created on the canvas until you click "Paste to Canvas"

## Design

The UI features a modern gradient aesthetic with:
- Purple gradient header (#667eea → #764ba2)
- Smooth animations and transitions
- Glassmorphism-inspired input fields
- Responsive hover effects

---

Made with 💜 by Antigravity
