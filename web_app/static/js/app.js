document.addEventListener("DOMContentLoaded", () => {
    initTabs();
    loadModels();
    loadPresets();
    loadComparisonTable();

    // Model Syncing
    document.getElementById("modelSelect").addEventListener("change", (e) => {
        syncModelToXAI(e.target.value);
    });
});

// Tab Switcher
function initTabs() {
    const tabBtns = document.querySelectorAll(".tab-btn");
    const tabContents = document.querySelectorAll(".tab-content");

    tabBtns.forEach(btn => {
        btn.addEventListener("click", () => {
            tabBtns.forEach(b => b.classList.remove("active"));
            tabContents.forEach(c => c.classList.remove("active"));

            btn.classList.add("active");
            const target = document.getElementById(btn.dataset.tab);
            if (target) target.classList.add("active");
        });
    });
}

// Global Variables
let currentPresets = {};
let customUploadedVectors = null;

// Fetch Available Models
async function loadModels() {
    try {
        const res = await fetch("/api/models");
        const data = await res.json();
        const select = document.getElementById("modelSelect");
        const shapModelSelect = document.getElementById("shapModelSelect");

        select.innerHTML = "";
        shapModelSelect.innerHTML = "";

        data.models.forEach(m => {
            if (m.available) {
                const opt1 = document.createElement("option");
                opt1.value = m.name;
                opt1.textContent = `${m.name} (${m.type.toUpperCase()})`;
                select.appendChild(opt1);

                const opt2 = document.createElement("option");
                opt2.value = m.name;
                opt2.textContent = `${m.name} (${m.type.toUpperCase()})`;
                shapModelSelect.appendChild(opt2);
            }
        });

        shapModelSelect.addEventListener("change", updateShapPlots);
        updateShapPlots();
    } catch (e) {
        console.error("Error loading models:", e);
    }
}

// Sync model from Detector tab to XAI tab
function syncModelToXAI(modelName) {
    const shapModelSelect = document.getElementById("shapModelSelect");
    if (shapModelSelect) {
        shapModelSelect.value = modelName;
        updateShapPlots();
    }
}

// Fetch Sample Attack Presets
async function loadPresets() {
    try {
        const res = await fetch("/api/presets");
        const data = await res.json();
        currentPresets = data.presets;
        const select = document.getElementById("presetSelect");
        select.innerHTML = "";

        Object.keys(currentPresets).forEach(attack => {
            const opt = document.createElement("option");
            opt.value = attack;
            opt.textContent = attack;
            select.appendChild(opt);
        });
    } catch (e) {
        console.error("Error loading presets:", e);
    }
}

// Toggle Input Mode (Preset vs Custom Upload)
function toggleSourceMode() {
    const mode = document.querySelector('input[name="sourceMode"]:checked').value;
    const presetBox = document.getElementById("presetBox");
    const uploadBox = document.getElementById("uploadBox");

    if (mode === "preset") {
        presetBox.style.display = "block";
        uploadBox.style.display = "none";
    } else {
        presetBox.style.display = "none";
        uploadBox.style.display = "block";
    }
}

// Upload CSV File
async function uploadCSV() {
    const fileInput = document.getElementById("csvFileInput");
    if (!fileInput.files || fileInput.files.length === 0) {
        alert("Please select a CSV file first!");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    try {
        const res = await fetch("/api/upload_csv", {
            method: "POST",
            body: formData
        });
        const data = await res.json();

        if (data.error) {
            alert("Upload Error: " + data.error);
            return;
        }

        customUploadedVectors = data.vectors;
        document.getElementById("uploadStatus").innerText = `✅ CSV Uploaded! ${data.rows} telemetry rows ready.`;

        const rowSelect = document.getElementById("rowSelect");
        rowSelect.innerHTML = "";
        for (let i = 0; i < data.rows; i++) {
            const opt = document.createElement("option");
            opt.value = i;
            opt.textContent = `Packet Row #${i + 1}`;
            rowSelect.appendChild(opt);
        }
        document.getElementById("rowSelectorContainer").style.display = "block";
    } catch (e) {
        alert("Upload Error: " + e);
    }
}

// Run Fast Prediction
async function runPrediction() {
    const modelName = document.getElementById("modelSelect").value;
    syncModelToXAI(modelName);

    const mode = document.querySelector('input[name="sourceMode"]:checked').value;
    let payload = { model_name: modelName };

    if (mode === "preset") {
        const attack = document.getElementById("presetSelect").value;
        payload.sample_idx = currentPresets[attack] || 0;
    } else {
        if (!customUploadedVectors) {
            alert("Please upload a CSV file first!");
            return;
        }
        const rowIdx = parseInt(document.getElementById("rowSelect").value);
        payload.custom_vector = customUploadedVectors[rowIdx];
    }

    const resultsPanel = document.getElementById("resultsPanel");
    resultsPanel.innerHTML = '<div style="text-align:center; padding:30px; color:#38bdf8;">⚡ Extracting features & running inference (< 5ms)...</div>';

    try {
        const startClientT = performance.now();
        const res = await fetch("/api/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
        const data = await res.json();
        const clientLatency = (performance.now() - startClientT).toFixed(1);

        if (data.error) {
            resultsPanel.innerHTML = `<div class="badge-attack">Error: ${data.error}</div>`;
            return;
        }

        const info = data.attack_info;
        const ev = data.evidence;
        const isAttack = info.is_attack;

        const badgeClass = isAttack ? "badge-attack" : "badge-normal";
        const statusTitle = isAttack ? `🚨 SYSTEM UNDER ATTACK: ${data.predicted_class.toUpperCase()}` : "✅ SYSTEM SECURE: NORMAL TRAFFIC";

        // Build Evidence Rows
        let evidenceRowsHTML = "";
        ev.features.forEach(f => {
            const devClass = (f.deviation !== "Normal") ? "dev-tag-high" : "dev-tag-normal";
            evidenceRowsHTML += `
                <tr>
                    <td><code>${f.feature}</code></td>
                    <td><strong>${f.value}</strong></td>
                    <td>${f.baseline}</td>
                    <td><span class="${devClass}">${f.deviation}</span></td>
                </tr>
            `;
        });

        // Probabilities
        let probsHTML = "";
        data.probabilities.forEach(p => {
            const pct = (p.probability * 100).toFixed(1);
            probsHTML += `
                <div class="prob-item">
                    <div class="prob-labels">
                        <span>${p.class}</span>
                        <span>${pct}%</span>
                    </div>
                    <div class="progress-bar-bg">
                        <div class="progress-bar-fill" style="width: ${pct}%"></div>
                    </div>
                </div>
            `;
        });

        resultsPanel.innerHTML = `
            <div class="${badgeClass}">${statusTitle}</div>

            <!-- Forensic Evidence Box -->
            <div class="evidence-box">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                    <h4 style="color:#38bdf8;">🔎 Forensic Telemetry Evidence & Proof of Attack</h4>
                    <span class="hash-badge">${ev.packet_hash}</span>
                </div>
                
                <table style="margin-bottom:12px;">
                    <thead>
                        <tr>
                            <th>Packet Feature</th>
                            <th>Observed Value</th>
                            <th>Normal Baseline</th>
                            <th>Anomalous Deviation</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${evidenceRowsHTML}
                    </tbody>
                </table>
            </div>

            <!-- Attack Mechanism & Vector Box -->
            <div style="background:rgba(15,23,42,0.8); border:1px solid #334155; padding:16px; border-radius:10px; margin-bottom:15px;">
                <h4 style="color:#38bdf8; margin-bottom:6px;">⚡ Attack Mechanism & Vector Breakdown</h4>
                <div style="font-size:0.95rem; margin-bottom:6px;"><strong>Classification</strong>: ${info.description}</div>
                <div style="font-size:0.9rem; color:#94a3b8; margin-bottom:10px;"><strong>Mechanism</strong>: ${info.mechanism}</div>
                <div style="font-size:0.88rem; background:rgba(56,189,248,0.1); border-left:3px solid #38bdf8; padding:8px 12px; border-radius:4px; color:#f8fafc;">
                    <strong>🛡️ Recommended SOC Mitigation</strong>: ${info.action}
                </div>
            </div>

            <div style="display:flex; justify-content:space-between; margin-bottom:15px; font-size:0.9rem; background:#0f172a; padding:10px 14px; border-radius:8px;">
                <div>Confidence: <strong>${(data.confidence * 100).toFixed(2)}%</strong></div>
                <div>Threat Level: <strong>${info.threat_level}</strong></div>
                <div>Model Latency: <strong>${data.latency_ms} ms</strong></div>
            </div>

            <h4 style="margin-bottom:10px; color:#38bdf8;">Probability Distribution across Attack Categories</h4>
            ${probsHTML}
        `;
    } catch (e) {
        resultsPanel.innerHTML = `<div class="badge-attack">Inference Error: ${e}</div>`;
    }
}

// Update SHAP Plots
function updateShapPlots() {
    const modelSelect = document.getElementById("shapModelSelect");
    if (!modelSelect || !modelSelect.value) return;

    const model = modelSelect.value;
    const safeM = model.toLowerCase().replace(/ /g, "_");

    const beeswarmImg = document.getElementById("shapBeeswarmImg");
    const barImg = document.getElementById("shapBarImg");
    const waterfallImg = document.getElementById("shapWaterfallImg");

    if (beeswarmImg) beeswarmImg.src = `/figures/shap_${safeM}_beeswarm.png?t=${Date.now()}`;
    if (barImg) barImg.src = `/figures/shap_${safeM}_bar.png?t=${Date.now()}`;
    if (waterfallImg) waterfallImg.src = `/figures/shap_${safeM}_waterfall.png?t=${Date.now()}`;
}

// Load Comparison Table
async function loadComparisonTable() {
    try {
        const res = await fetch("/api/comparison_data");
        const data = await res.json();
        const tbody = document.getElementById("comparisonTableBody");
        if (!tbody) return;

        tbody.innerHTML = "";

        data.forEach(row => {
            const tr = document.createElement("tr");
            tr.innerHTML = `
                <td><strong>${row.Model}</strong></td>
                <td>${row.Category}</td>
                <td>${(row.Accuracy * 100).toFixed(2)}%</td>
                <td>${(row.Precision * 100).toFixed(2)}%</td>
                <td>${(row.Recall * 100).toFixed(2)}%</td>
                <td><strong>${(row["F1 Score"] * 100).toFixed(2)}%</strong></td>
                <td>${row["Training Time"].toFixed(2)}s</td>
                <td>${row["Testing Time"].toFixed(3)}s</td>
            `;
            tbody.appendChild(tr);
        });
    } catch (e) {
        console.error("Error loading comparison table:", e);
    }
}
