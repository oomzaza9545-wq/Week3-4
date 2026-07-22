<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My ThingSpeak Dashboard</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            text-align: center;
            background-color: #f4f4f9;
            margin-top: 50px;
        }
        h1 {
            color: #333;
        }
        .dashboard-container {
            margin-top: 20px;
        }
        iframe {
            margin: 10px;
            border: 1px solid #cccccc;
            background: #fff;
            border-radius: 8px;
        }
    </style>
</head>
<body>

    <h1>IOT Dashboard Project</h1>
    <p>แสดงผลกราฟข้อมูลจาก ThingSpeak Channel ID: 3428767</p>

    <div class="dashboard-container">
        <!-- ฝัง IFrame กราฟ Field 1 -->
        <iframe width="450" height="260" src="https://thingspeak.com/channels/3428767/charts/1?dynamic=true"></iframe>
        
        <!-- ฝัง IFrame กราฟ Field 2 -->
        <iframe width="450" height="260" src="https://thingspeak.com/channels/3428767/charts/2?dynamic=true"></iframe>
    </div>

</body>
</html>