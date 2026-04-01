<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hogwarts Sorting Hat</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            text-align: center;
            margin-top: 50px;
            background-color: #f0f0f0;
        }
        h1 {
            color: #4a2c0b;
        }
        button {
            padding: 10px 20px;
            font-size: 18px;
            margin-top: 20px;
            cursor: pointer;
        }
        #result {
            margin-top: 30px;
            font-size: 24px;
            font-weight: bold;
        }
    </style>
</head>
<body>

    <h1>The Sorting Hat ️</h1>
    <p>Enter your name and the Sorting Hat will assign you to a house!</p>

    <input type="text" id="name" placeholder="Your name" style="padding: 8px; font-size: 18px; width: 250px;">
    <br><br>
    <button onclick="sortStudent()">Sort me into a house!</button>

    <div id="result"></div>

    <script>
        function sortStudent() {
            const nameInput = document.getElementById("name").value.trim();
            const resultDiv = document.getElementById("result");

            if (nameInput === "") {
                resultDiv.innerHTML = "<p style='color:red;'>Please enter your name!</p>";
                return;
            }

            const randomNumber = Math.floor(Math.random() * 4) + 1;

            let house = "";

            if (randomNumber === 1) {
                house = "Gryffindor";
            }
            else if (randomNumber === 2) {
                house = "Slytherin";
            }
            else if (randomNumber === 3) {
                house = "Hufflepuff";
            }
            else {
                house = "Ravenclaw";
            }

            resultDiv.innerHTML = <p>${nameInput}, you are ${house}.</p>;
        }
    </script>

</body>
</html>