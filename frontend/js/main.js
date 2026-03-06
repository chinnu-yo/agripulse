// Determine API URL based on environment (fallback to localhost for dev)
const isProd = window.location.hostname !== 'localhost' && window.location.hostname !== '127.0.0.1';
const API_URL = isProd ? 'https://agripulse-api.onrender.com/api/analyze' : 'http://127.0.0.1:5000/api/analyze';

document.getElementById('upload-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    const fileInput = document.getElementById('csv-file');
    const cropSelect = document.getElementById('crop-select');
    const errorBox = document.getElementById('error-box');

    // Hide errors, show loader
    errorBox.classList.add('hidden');
    document.getElementById('upload-section').classList.add('hidden');
    document.getElementById('loading-section').classList.remove('hidden');

    const formData = new FormData();
    formData.append('csv_file', fileInput.files[0]);
    formData.append('target_crop', cropSelect.value);

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.details || result.error || 'Unknown error occurred');
        }

        displayResults(result);
    } catch (error) {
        showError(error.message);
    }
});

function displayResults(data) {
    document.getElementById('loading-section').classList.add('hidden');
    document.getElementById('results-section').classList.remove('hidden');

    // Set colors
    let colorClass;
    const health = data.health_metrics.overall_health;

    if (health === 'Optimal') {
        colorClass = 'bg-green';
    } else if (health === 'Deficient') {
        colorClass = 'bg-yellow';
    } else {
        colorClass = 'bg-red';
    }

    // Update Score Circle
    const scoreCircle = document.getElementById('score');
    scoreCircle.textContent = Math.round(data.recommendation.suitability_score) + '%';
    scoreCircle.className = 'score-circle ' + colorClass;

    // Update Health Badge
    const healthBadge = document.getElementById('health');
    healthBadge.textContent = health;
    healthBadge.className = 'health-badge ' + colorClass;

    // Update Deficiencies
    const defList = document.getElementById('deficiencies-list');
    defList.innerHTML = '';
    const deficiencies = data.health_metrics.critical_deficiencies;

    if (deficiencies.length === 0) {
        defList.innerHTML = '<li>✅ No critical deficiencies</li>';
    } else {
        deficiencies.forEach(def => {
            const li = document.createElement('li');
            li.textContent = '❌ ' + def.replace('_', ' ');
            li.style.color = 'var(--critical-red)';
            li.style.fontWeight = 'bold';
            defList.appendChild(li);
        });
    }

    // Fertilizer Plan
    document.getElementById('fertilizer-plan').textContent = data.recommendation.fertilizer_plan;

    // AI Explanation
    document.getElementById('ai-explanation').textContent = data.ai_explanation;

    // JSON Output
    const jsonOutput = document.getElementById('json-output');
    jsonOutput.textContent = JSON.stringify(data, null, 2);
    console.log("Analysis Result JSON Schema:", data);
}

function showError(message) {
    document.getElementById('loading-section').classList.add('hidden');
    document.getElementById('upload-section').classList.remove('hidden');

    const errorBox = document.getElementById('error-box');
    errorBox.textContent = `Error: ${message}`;
    errorBox.classList.remove('hidden');
}

// Toggle JSON panel
document.getElementById('toggle-json').addEventListener('click', () => {
    const jsonPanel = document.getElementById('json-output');
    jsonPanel.classList.toggle('hidden');
});

// Reset Button
document.getElementById('reset-btn').addEventListener('click', () => {
    document.getElementById('results-section').classList.add('hidden');
    document.getElementById('upload-section').classList.remove('hidden');
    document.getElementById('upload-form').reset();
    document.getElementById('json-output').classList.add('hidden');
});
