<!DOCTYPE html>
<html lang="fi">
    
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Videon lataus</title>
<link rel="stylesheet" href="styles.css">
<script src="script.js" defer></script>
</head>

<body>

<header>

<form action="upload.php" method="POST" enctype="multipart/form-data">

    <h2>Valitse video</h2>

    <input type="file" name="video" accept="video/*" required>

    <br><br>

    <button type="submit">Lataa video</button>

</form>

</header>



</body>
</html>