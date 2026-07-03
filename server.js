const express = require('express');
const cors = require('cors');
const path = require('path');

const { spawn } = require('child_process');

const app = express();

// =====================================================
// MIDDLEWARE
// =====================================================

app.use(cors());

app.use(express.json());

// =====================================================
// SERVE FRONTEND FILES
// =====================================================

app.use(

    express.static(

        path.join(__dirname, '../frontend')

    )

);

// =====================================================
// HOME ROUTE
// =====================================================

app.get('/', (req, res) => {

    res.sendFile(

        path.join(

            __dirname,
            '../frontend/index.html'

        )

    );

});

// =====================================================
// PREDICTION API
// =====================================================

app.post('/api/predict', (req, res) => {

    try {

        // =================================================
        // GET INPUT VALUES
        // =================================================

        const {

            density,
            yield_strength,
            max_temperature

        } = req.body;

        // =================================================
        // VALIDATION
        // =================================================

        if (

            density === undefined ||
            yield_strength === undefined ||
            max_temperature === undefined

        ) {

            return res.json({

                success: false,

                error: 'Missing input values'

            });

        }

        // =================================================
        // PYTHON FILE PATH
        // =================================================

        const pythonFile = path.join(

            __dirname,

            '../python_ai/predict.py'

        );

        // =================================================
        // SPAWN PYTHON PROCESS
        // =================================================

        const pythonProcess = spawn(

            'python',

            [

                pythonFile,

                density.toString(),

                yield_strength.toString(),

                max_temperature.toString()

            ]

        );

        let result = '';

        let errorOutput = '';

        // =================================================
        // CAPTURE PYTHON STDOUT
        // =================================================

        pythonProcess.stdout.on('data', (data) => {

            result += data.toString();

        });

        // =================================================
        // CAPTURE PYTHON STDERR
        // =================================================

        pythonProcess.stderr.on('data', (data) => {

            errorOutput += data.toString();

        });

        // =================================================
        // HANDLE PROCESS CLOSE
        // =================================================

        pythonProcess.on('close', (code) => {

            console.log('\n================================');
            console.log('PYTHON OUTPUT');
            console.log('================================');

            console.log(result);

            if (errorOutput) {

                console.log('\n================================');
                console.log('PYTHON ERROR');
                console.log('================================');

                console.log(errorOutput);

            }

            // =============================================
            // IF PYTHON ERROR EXISTS
            // =============================================

            if (errorOutput) {

                return res.json({

                    success: false,

                    error: errorOutput

                });

            }

            // =============================================
            // EMPTY OUTPUT CHECK
            // =============================================

            if (!result || result.trim() === '') {

                return res.json({

                    success: false,

                    error: 'Empty response from Python script'

                });

            }

            // =============================================
            // PARSE JSON
            // =============================================

            try {

                const jsonData = JSON.parse(

                    result.trim()

                );

                res.json(jsonData);

            }

            catch (parseError) {

                console.log('\n================================');
                console.log('JSON PARSE ERROR');
                console.log('================================');

                console.log(parseError);

                res.json({

                    success: false,

                    error: 'Invalid JSON returned from Python',

                    raw_output: result

                });

            }

        });

    }

    catch (serverError) {

        console.log('\n================================');
        console.log('SERVER ERROR');
        console.log('================================');

        console.log(serverError);

        res.json({

            success: false,

            error: serverError.toString()

        });

    }

});

// =====================================================
// START SERVER
// =====================================================

const PORT = 3000;

app.listen(PORT, () => {

    console.log('\n================================');

    console.log(

        `Server running on http://localhost:${PORT}`

    );

    console.log('================================\n');

});