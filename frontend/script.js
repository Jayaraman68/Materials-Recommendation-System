// =====================================================
// SLIDER VALUE DISPLAY
// =====================================================

const densitySlider = document.getElementById('density');

const yieldSlider = document.getElementById('yield_strength');

const tempSlider = document.getElementById('max_temperature');

densitySlider.oninput = () => {

    document.getElementById(

        'densityValue'

    ).innerText = densitySlider.value;

};

yieldSlider.oninput = () => {

    document.getElementById(

        'yieldValue'

    ).innerText = yieldSlider.value;

};

tempSlider.oninput = () => {

    document.getElementById(

        'tempValue'

    ).innerText = tempSlider.value;

};

// =====================================================
// PREDICTION FUNCTION
// =====================================================

async function predictMaterial() {

    const density = densitySlider.value;

    const yield_strength = yieldSlider.value;

    const max_temperature = tempSlider.value;

    const response = await fetch(

        'http://localhost:3000/api/predict',

        {

            method: 'POST',

            headers: {

                'Content-Type': 'application/json'

            },

            body: JSON.stringify({

                density,
                yield_strength,
                max_temperature

            })

        }

    );

    const data = await response.json();

    const resultsDiv = document.getElementById(

        'results'

    );

    resultsDiv.innerHTML = '';

    // =================================================
    // ERROR
    // =================================================

    if (!data.success) {

        resultsDiv.innerHTML = `

            <div class="error">

                ${data.message || data.error}

            </div>

        `;

        return;

    }

    // =================================================
    // TABLE OUTPUT
    // =================================================

    let html = `

        <table>

            <tr>

                <th>Material</th>

                <th>Match Score (%)</th>

                <th>Process</th>

                <th>Thermal Conductivity</th>

                <th>Electrical Conductivity</th>

                <th>Uses</th>

            </tr>

    `;

    data.recommendations.forEach((item) => {

        html += `

            <tr>

                <td>${item.material}</td>

                <td>${item.match_score}</td>

                <td>${item.process}</td>

                <td>${item.thermal_conductivity}</td>

                <td>${item.electrical_conductivity}</td>

                <td>${item.uses}</td>

            </tr>

        `;

    });

    html += `</table>`;

    resultsDiv.innerHTML = html;

}