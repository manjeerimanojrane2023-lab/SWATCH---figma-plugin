import os

file_path = r'C:\Users\Manjeeri\.gemini\antigravity\scratch\smart-variant\ui.html'

new_html_body = r"""
        /* --- GLOBAL VARIABLES --- */
        :root {
            --bg-color: #F8F8F8;
            --text-main: #1E1E1E;
            --text-secondary: #757575;
            --accent-color: #2C2C2C;
            --border-color: #E6E6E6;
            --white: #FFFFFF;
            --font-main: 'Outfit', sans-serif;
            --font-header: 'ClashDisplayMedium', sans-serif;
            --font-display: 'Array', sans-serif;
            --primary-blue: #000000; /* Rebranding to monochrome/sleek as per new design hints or keep blue? Node 135:585 usually implies a specific look. keeping calm neutral for now, using black/dark gray as primary */
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: var(--font-main);
            background-color: var(--bg-color);
            color: var(--text-main);
            overflow: hidden; 
            height: 100vh;
            display: flex;
            flex-direction: column;
        }

        /* --- UTILITIES --- */
        .hidden { display: none !important; }
        .flex { display: flex; }
        .flex-col { flex-direction: column; }
        .items-center { align-items: center; }
        .justify-between { justify-content: space-between; }
        .w-full { width: 100%; }

        /* --- VIEWS --- */
        .view {
            display: none;
            flex-direction: column;
            width: 100%;
            height: 100%;
            padding: 24px;
            animation: fadeIn 0.3s ease-out;
        }
        .view.active { display: flex; }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        /* --- SCREEN 1: SETUP --- */
        #view-setup {
            padding: 24px;
            background: var(--bg-color);
        }

        .header-logo {
            font-family: 'Array', sans-serif;
            font-size: 24px;
            color: var(--text-main);
            letter-spacing: 2px;
            margin-bottom: 24px;
            text-transform: uppercase;
        }

        .panels-container {
            display: flex;
            gap: 16px;
            flex: 1;
            overflow: hidden;
            margin-bottom: 20px;
        }

        .panel {
            flex: 1;
            background: var(--white);
            border-radius: 16px;
            padding: 16px;
            display: flex;
            flex-direction: column;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
            border: 1px solid var(--border-color);
        }

        .panel-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 12px;
            padding-bottom: 12px;
            border-bottom: 1px solid var(--border-color);
        }

        .panel-title {
            font-family: var(--font-header);
            font-size: 16px;
            color: var(--text-main);
        }

        .action-link {
            font-size: 12px;
            color: var(--text-secondary);
            cursor: pointer;
            text-decoration: none;
            font-weight: 500;
        }
        .action-link:hover { color: var(--accent-color); }

        .list-scroll {
            flex: 1;
            overflow-y: auto;
            padding-right: 4px;
        }
        .list-scroll::-webkit-scrollbar { width: 4px; }
        .list-scroll::-webkit-scrollbar-thumb { background: #eee; border-radius: 4px; }

        /* Layers */
        .layer-row {
            display: flex;
            align-items: center;
            padding: 10px;
            border-radius: 8px;
            cursor: pointer;
            transition: background 0.1s;
            margin-bottom: 4px;
        }
        .layer-row:hover { background: #F5F5F5; }
        .layer-row.selected { background: #F0F0F0; }

        .custom-checkbox {
            width: 18px;
            height: 18px;
            border: 1.5px solid #C0C0C0;
            border-radius: 5px;
            margin-right: 12px;
            position: relative;
            transition: all 0.2s;
        }
        .layer-row.selected .custom-checkbox {
            background: var(--accent-color);
            border-color: var(--accent-color);
        }
        .layer-row.selected .custom-checkbox::after {
            content: '';
            position: absolute;
            left: 5px;
            top: 1px;
            width: 4px;
            height: 8px;
            border: solid white;
            border-width: 0 2px 2px 0;
            transform: rotate(45deg);
        }

        .layer-label {
            font-family: var(--font-header); /* As per ClashDisplay-Regular use */
            font-size: 14px;
            color: var(--text-main);
        }

        /* Colors */
        .color-row {
            display: flex;
            align-items: center;
            background: #FAFAFA;
            border: 1px solid var(--border-color);
            border-radius: 10px;
            padding: 8px;
            margin-bottom: 8px;
        }
        
        .color-swatch {
            width: 32px;
            height: 32px;
            border-radius: 8px;
            margin-right: 10px;
            border: 1px solid rgba(0,0,0,0.05);
        }

        .color-val {
            flex: 1;
            font-family: var(--font-main);
            font-size: 13px;
            color: var(--text-main);
            background: transparent;
            border: none;
        }
        .color-val:focus { outline: none; }

        .icon-btn {
            width: 24px;
            height: 24px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            opacity: 0.4;
            transition: opacity 0.2s;
        }
        .icon-btn:hover { opacity: 1; }

        .add-btn {
            width: 100%;
            padding: 10px;
            border: 1px dashed #C0C0C0;
            border-radius: 10px;
            color: var(--text-secondary);
            font-size: 13px;
            cursor: pointer;
            background: transparent;
            margin-top: 8px;
            transition: all 0.2s;
        }
        .add-btn:hover {
            border-color: var(--accent-color);
            color: var(--accent-color);
        }

        .generate-btn {
            width: 100%;
            height: 56px;
            background: var(--accent-color);
            color: white;
            border: none;
            border-radius: 12px;
            font-family: 'Array', sans-serif;
            font-size: 20px;
            letter-spacing: 1px;
            cursor: pointer;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            transition: transform 0.1s;
        }
        .generate-btn:hover { transform: translateY(-2px); }
        .generate-btn:active { transform: translateY(0); }

        /* --- SCREEN 2: GRID --- */
        #view-grid {
            padding: 0;
            background: #FAFAFA;
        }

        .nav-header {
            padding: 20px 24px;
            display: flex;
            align-items: center;
            background: var(--white);
            border-bottom: 1px solid var(--border-color);
        }

        .back-circle {
            width: 36px;
            height: 36px;
            border-radius: 50%;
            border: 1px solid #E0E0E0;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            margin-right: 16px;
            transition: background 0.2s;
        }
        .back-circle:hover { background: #F5F5F5; }

        .nav-title {
            font-family: var(--font-header);
            font-size: 20px;
            color: var(--text-main);
        }

        .grid-layout {
            padding: 24px;
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
            gap: 20px;
            overflow-y: auto;
            flex: 1;
        }

        .card {
            background: var(--white);
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 2px 8px rgba(0,0,0,0.04);
            cursor: pointer;
            transition: transform 0.2s;
            aspect-ratio: 1.4;
            display: flex;
            align-items: center;
            justify-content: center;
            border: 1px solid transparent;
        }
        .card:hover {
            transform: translateY(-4px);
            box-shadow: 0 8px 16px rgba(0,0,0,0.08);
            border-color: var(--border-color);
        }
        .card img {
            max-width: 100%;
            max-height: 100%;
            object-fit: contain;
        }

        .footer-action {
            display: flex;
            justify-content: center;
            padding: 16px;
            background: transparent;
        }
        
        .load-more {
            background: white;
            border: 1px solid var(--border-color);
            padding: 10px 24px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: 500;
            cursor: pointer;
            color: var(--text-main);
        }
        .load-more:hover { background: #F9F9F9; }

        /* --- SCREEN 3: PREVIEW --- */
        #view-detail {
            padding: 0;
            background: #FAFAFA;
        }

        .preview-stage {
            flex: 1;
            padding: 40px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: #F2F2F2;
        }

        .preview-box {
            background: white;
            padding: 16px;
            border-radius: 8px;
            box-shadow: 0 12px 32px rgba(0,0,0,0.08);
            max-width: 100%;
            max-height: 100%;
            display: flex;
        }
        .preview-box img {
            max-width: 100%;
            max-height: 100%;
            object-fit: contain;
        }

        .bottom-bar {
            padding: 20px 24px;
            background: white;
            border-top: 1px solid var(--border-color);
            display: flex;
            justify-content: flex-end;
        }

        .paste-btn {
            background: var(--accent-color);
            color: white;
            padding: 14px 32px;
            border-radius: 10px;
            border: none;
            font-family: var(--font-display);
            font-size: 18px;
            cursor: pointer;
        }
        .paste-btn:hover { opacity: 0.9; }

    </style>
</head>
<body>

    <!-- SETUP VIEW -->
    <div id="view-setup" class="view active">
        <div class="header-logo">SWATCH</div>
        <div class="panels-container">
            <!-- Layers -->
            <div class="panel">
                <div class="panel-header">
                    <span class="panel-title">Layers</span>
                    <span class="action-link" id="select-all">Select All</span>
                </div>
                <div class="list-scroll" id="layer-list">
                    <!-- JS Injected -->
                </div>
            </div>
            <!-- Colors -->
            <div class="panel">
                <div class="panel-header">
                    <span class="panel-title">Colors</span>
                </div>
                <div class="list-scroll" id="color-list">
                    <!-- JS Injected -->
                </div>
                <button class="add-btn" id="add-color">+ Add Color</button>
            </div>
        </div>
        <button class="generate-btn" id="gen-btn">GENERATE VARIANTS</button>
    </div>

    <!-- GRID VIEW -->
    <div id="view-grid" class="view">
        <div class="nav-header">
            <div class="back-circle" id="grid-back">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#333" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>
            </div>
            <span class="nav-title">Variants</span>
        </div>
        <div class="grid-layout" id="grid-container"></div>
        <div class="footer-action">
            <button class="load-more" id="load-more" style="display:none">Load More</button>
        </div>
    </div>

    <!-- PREVIEW VIEW -->
    <div id="view-detail" class="view">
        <div class="nav-header">
            <div class="back-circle" id="detail-back">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#333" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>
            </div>
            <span class="nav-title">Preview</span>
        </div>
        <div class="preview-stage">
            <div class="preview-box">
                <img id="detail-img" src="">
            </div>
        </div>
        <div class="bottom-bar">
            <button class="paste-btn" id="paste-btn">PASTE TO CANVAS</button>
        </div>
    </div>

    <script>
        // --- STATE ---
        let layers = [];
        let colors = ['#E5E5E5', '#333333', '#FF5733'];
        let variants = [];
        let currentVariant = null;

        // --- INIT ---
        window.onload = () => {
            renderColors();
            // Ask for frame info manually if not auto-sent
            // But usually plugin sends it on load.
        };

        window.onmessage = (event) => {
            const msg = event.data.pluginMessage;
            if (!msg) return;

            if (msg.type === 'frame-info') {
                // Initialize layers
                layers = msg.layers.map(l => ({ ...l, selected: true })); // select all by default
                renderLayers();
            }
            else if (msg.type === 'variants-generated') {
                if (msg.isFirstBatch) {
                    variants = msg.variants;
                    const container = document.getElementById('grid-container');
                    container.innerHTML = '';
                    navigate('grid');
                } else {
                    variants = [...variants, ...msg.variants];
                }
                
                renderGrid(msg.variants);
                document.getElementById('load-more').style.display = msg.hasMore ? 'block' : 'none';
            }
            else if (msg.type === 'paste-complete') {
                const btn = document.getElementById('paste-btn');
                const prevText = btn.textContent;
                btn.textContent = "PASTED!";
                setTimeout(() => btn.textContent = prevText, 2000);
            }
        };

        // --- NAV ---
        function navigate(viewId) {
            document.querySelectorAll('.view').forEach(el => el.classList.remove('active'));
            document.getElementById(`view-${viewId}`).classList.add('active');
        }

        document.getElementById('grid-back').onclick = () => navigate('setup');
        document.getElementById('detail-back').onclick = () => navigate('grid');

        // --- LAYERS ---
        function renderLayers() {
            const container = document.getElementById('layer-list');
            container.innerHTML = '';
            
            layers.forEach((l, i) => {
                const row = document.createElement('div');
                row.className = `layer-row ${l.selected ? 'selected' : ''}`;
                row.onclick = () => toggleLayer(i);
                
                const cb = document.createElement('div');
                cb.className = 'custom-checkbox';
                
                const label = document.createElement('div');
                label.className = 'layer-label';
                label.textContent = l.name;
                
                row.appendChild(cb);
                row.appendChild(label);
                container.appendChild(row);
            });
            updateSelectText();
        }

        function toggleLayer(idx) {
            layers[idx].selected = !layers[idx].selected;
            renderLayers();
        }

        document.getElementById('select-all').onclick = () => {
            const allSelected = layers.every(l => l.selected);
            layers.forEach(l => l.selected = !allSelected);
            renderLayers();
        };

        function updateSelectText() {
            const allSelected = layers.length > 0 && layers.every(l => l.selected);
            document.getElementById('select-all').textContent = allSelected ? "Deselect All" : "Select All";
        }

        // --- COLORS ---
        function renderColors() {
            const container = document.getElementById('color-list');
            container.innerHTML = '';
            
            colors.forEach((c, i) => {
                const row = document.createElement('div');
                row.className = 'color-row';
                
                const swatch = document.createElement('div');
                swatch.className = 'color-swatch';
                swatch.style.backgroundColor = c;
                
                const input = document.createElement('input');
                input.className = 'color-val';
                input.value = c;
                input.onchange = (e) => {
                    colors[i] = e.target.value;
                    renderColors();
                };
                
                const del = document.createElement('div');
                del.className = 'icon-btn';
                del.innerHTML = '×';
                del.onclick = () => {
                    colors.splice(i, 1);
                    renderColors();
                };
                
                row.appendChild(swatch);
                row.appendChild(input);
                row.appendChild(del);
                container.appendChild(row);
            });
        }

        document.getElementById('add-color').onclick = () => {
            colors.push('#FFFFFF');
            renderColors();
        };

        // --- GENERATE ---
        document.getElementById('gen-btn').onclick = () => {
            const selectedIds = layers.filter(l => l.selected).map(l => l.id);
            if (selectedIds.length === 0) return alert('Select at least 1 layer');
            
            parent.postMessage({
                pluginMessage: {
                    type: 'generate-variants',
                    layerIds: selectedIds,
                    colors: colors
                }
            }, '*');
        };

        document.getElementById('load-more').onclick = () => {
            parent.postMessage({ pluginMessage: { type: 'load-more' } }, '*');
        };

        // --- GRID ---
        function renderGrid(batch) {
            const container = document.getElementById('grid-container');
            batch.forEach(v => {
                const card = document.createElement('div');
                card.className = 'card';
                
                const img = document.createElement('img');
                const blob = new Blob([new Uint8Array(v.imageByteData)], { type: 'image/png' });
                img.src = URL.createObjectURL(blob);
                
                card.appendChild(img);
                card.onclick = () => openDetail(v, img.src);
                container.appendChild(card);
            });
        }

        function openDetail(v, src) {
            currentVariant = v;
            document.getElementById('detail-img').src = src;
            navigate('detail');
        }

        document.getElementById('paste-btn').onclick = () => {
            if (!currentVariant) return;
            parent.postMessage({
                pluginMessage: {
                    type: 'paste-variant',
                    variant: currentVariant
                }
            }, '*');
        };

    </script>
</body>
</html>
"""

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Find ":root {"
    cut_idx = 0
    for i, line in enumerate(lines):
        if ':root {' in line:
            cut_idx = i
            break
    
    if cut_idx > 0:
        final_content = "".join(lines[:cut_idx]) + new_html_body
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(final_content)
        print("Successfully updated ui.html")
    else:
        print("Could not find start point")

except Exception as e:
    print(f"Error: {e}")
