<?php
// Simple syntax and sanity check for PHP Frontend

echo "Checking PHP syntax for Frontend files...\n";

$files = [
    __DIR__ . '/../src/index.php'
];

$errors = 0;
foreach ($files as $file) {
    if (!file_exists($file)) {
        echo "[ไม่ผ่าน] File not found: $file\n";
        $errors++;
        continue;
    }

    $output = [];
    $return_var = 0;
    exec("php -l " . escapeshellarg($file), $output, $return_var);

    if ($return_var === 0) {
        echo "[ผ่าน] Syntax OK: " . basename($file) . "\n";
    } else {
        echo "[ไม่ผ่าน] Syntax Error in " . basename($file) . ":\n";
        echo implode("\n", $output) . "\n";
        $errors++;
    }
}

if ($errors > 0) {
    echo "\nFrontend test failed with $errors error(s).\n";
    exit(1);
}

echo "\nAll PHP Frontend tests passed successfully!\n";
exit(0);
