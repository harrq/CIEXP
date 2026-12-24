
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Power Calculator</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            text-align: center;
            padding: 50px;
        }

        .container {
            background: white;
            padding: 30px;
            max-width: 400px;
            margin: auto;
            border-radius: 10px;
            box-shadow: 0 0 10px #ccc;
        }

        input {
            padding: 10px;
            width: 80%;
            margin: 15px;
            font-size: 16px;
        }

        button {
            padding: 10px 20px;
            background-color: #007bff;
            color: white;
            border: none;
            cursor: pointer;
            border-radius: 5px;
        }

        button:hover {
            background-color: #0056b3;
        }

        .results {
            margin-top: 20px;
            text-align: left;
        }
    </style>
</head>

<body>

    <div class="container">

        <h1>Power Calculator</h1>

        <p>Enter a number to calculate its square, cube, and fifth power.</p>

        <input type="number" id="number" value="1" step="1">

        <br>

        <button onclick="calculatePower()">Calculate</button>

        <div class="results" id="results"></div>

    </div>

    <script>
        function calculatePower() {

            // Get user input
            let n = Number(document.getElementById("number").value);

            // Calculate results
            let square = n ** 2;
            let cube = n ** 3;
            let fifth_power = n ** 5;

            // Display results
            document.getElementById("results").innerHTML = `
                <h3>Results:</h3>
                <p>The square of ${n} is: ${square}</p>
                <p>The cube of ${n} is: ${cube}</p>
                <p>The fifth power of ${n} is: ${fifth_power}</p>
            `;
        }
    </script>

</body>
</html>
