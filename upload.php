<?php

require 'config.php';

$uploadDir = "uploads/";

if  (!is_dir($uploadDir)) {
    mkdir($uploadDir, 0777, true);
}

if(isset($_FILES["video"])) {
 
    $id = time();
    $originalName = basename($_FILES["video"]["name"]);

    $videoFile = $uploadDir . $id . "_" . $originalName;
    $srtFile   = $uploadDir . $id . ".srt";

    if(move_uploaded_file($_FILES["video"]["tmp_name"], $videoFile)) {

        $stmt = $pdo->prepare("
            INSERT INTO videos (filename, srt_filename, status)
            VALUES (:filename, :srt_filename, :status)
        ");

        $stmt->execute([
            'filename' => $videoFile,
            'srt_filename' => $srtFile,
            'status' => 'processing'
        ]);

        echo "Video uploaded successfully!";

         $cmd = "python transcript.py "
            . escapeshellarg($videoFile) . " "
            . escapeshellarg($srtFile);

        exec($cmd . " 2>&1", $out, $code);

        echo "<pre>";
        print_r($out);
        echo "</pre>";

    } else {
        echo "Error uploading video.";
    }
}
?>