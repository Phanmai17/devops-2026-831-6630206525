<?php
// DevOps Course Sample Application - PHP Frontend
$backend_url = getenv('BACKEND_URL') ?: 'http://backend:8080';

// Backend Health Check
$backend_online = false;
$backend_data = null;
$error_message = '';

$ch = curl_init($backend_url . '/healthz');
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_TIMEOUT, 3);
$response = curl_exec($ch);
$http_code = curl_getinfo($ch, CURLINFO_HTTP_CODE);

if ($response !== false && $http_code === 200) {
    $backend_online = true;
    $backend_data = json_decode($response, true);
} else {
    $error_message = curl_error($ch) ?: "HTTP Status: $http_code";
}
curl_close($ch);

// Greeting Interaction
$greeting_result = null;
$student_name = isset($_GET['name']) ? trim($_GET['name']) : '';

if (!empty($student_name)) {
    $ch = curl_init($backend_url . '/api/v1/hello/' . urlencode($student_name));
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_TIMEOUT, 3);
    $greet_resp = curl_exec($ch);
    if ($greet_resp !== false) {
        $greeting_result = json_decode($greet_resp, true);
    }
    curl_close($ch);
}
?>
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DevOps Multi-Tier Showcase | KU Sriracha</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Sarabun:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        body { font-family: 'Sarabun', sans-serif; }
    </style>
</head>
<body class="bg-slate-50 text-slate-800 min-h-screen flex flex-col justify-between">

    <!-- Header -->
    <header class="bg-gradient-to-r from-emerald-800 to-teal-700 text-white shadow-md">
        <div class="max-w-6xl mx-auto px-4 py-6 flex flex-col md:flex-row justify-between items-center gap-4">
            <div>
                <span class="bg-emerald-600/60 text-xs px-2.5 py-1 rounded-full uppercase tracking-wider font-semibold border border-emerald-400/40">
                    03659331-66 DevOps & CI/CD
                </span>
                <h1 class="text-2xl md:text-3xl font-bold mt-2">DevOps Multi-Tier Showcase Application</h1>
                <p class="text-emerald-100 text-sm mt-1">สถาปัตยกรรม 2-Tier: Frontend (PHP) + Backend (Python FastAPI) บน Docker</p>
            </div>
            <div class="text-right text-xs text-emerald-200">
                <p>Host: <span class="font-mono font-bold text-white"><?= gethostname() ?></span></p>
                <p>PHP Version: <span class="font-mono font-bold text-white"><?= phpversion() ?></span></p>
            </div>
        </div>
    </header>

    <!-- Main Container -->
    <main class="max-w-6xl mx-auto px-4 py-8 flex-grow w-full space-y-6">

        <!-- Architecture Overview Banner -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">

            <!-- Frontend Card -->
            <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-6 flex flex-col justify-between">
                <div>
                    <div class="flex items-center justify-between mb-4">
                        <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-indigo-50 text-indigo-700 border border-indigo-200">
                             Web Frontend Tier
                        </span>
                        <span class="inline-flex items-center gap-1 text-xs font-semibold text-emerald-600">
                            <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span> Online
                        </span>
                    </div>
                    <h2 class="text-xl font-bold text-slate-900">PHP 8.2 + Apache</h2>
                    <p class="text-sm text-slate-600 mt-1">รับผิดชอบการสร้างหน้าเว็บ แสดงผล UI และติดต่อประสานงานกับ Backend ผ่าน Docker Network</p>
                </div>
                <div class="mt-6 pt-4 border-t border-slate-100 text-xs text-slate-500 space-y-1">
                    <p>Docker Container: <code class="bg-slate-100 px-2 py-0.5 rounded text-indigo-700"><?= gethostname() ?></code></p>
                    <p>Configured Backend URL: <code class="bg-slate-100 px-2 py-0.5 rounded text-slate-700"><?= htmlspecialchars($backend_url) ?></code></p>
                </div>
            </div>

            <!-- Backend Card -->
            <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-6 flex flex-col justify-between">
                <div>
                    <div class="flex items-center justify-between mb-4">
                        <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-blue-50 text-blue-700 border border-blue-200">
                             REST API Backend Tier
                        </span>
                        <?php if ($backend_online): ?>
                            <span class="inline-flex items-center gap-1 text-xs font-semibold text-emerald-600">
                                <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span> Healthy
                            </span>
                        <?php else: ?>
                            <span class="inline-flex items-center gap-1 text-xs font-semibold text-rose-600">
                                <span class="w-2 h-2 rounded-full bg-rose-500"></span> Unreachable
                            </span>
                        <?php endif; ?>
                    </div>
                    <h2 class="text-xl font-bold text-slate-900">Python 3.11 + FastAPI</h2>
                    <p class="text-sm text-slate-600 mt-1">ให้บริการ Business Logic, Data Processing, และส่งข้อมูลกลับในรูปแบบ RESTful JSON</p>
                </div>

                <div class="mt-6 pt-4 border-t border-slate-100 text-xs text-slate-500 space-y-1">
                    <?php if ($backend_online): ?>
                        <p>Backend Status: <span class="text-emerald-600 font-semibold"><?= htmlspecialchars($backend_data['status'] ?? 'unknown') ?></span></p>
                        <p>Backend Version: <span class="font-mono text-slate-700"><?= htmlspecialchars($backend_data['version'] ?? 'unknown') ?></span></p>
                        <p>Backend Container ID: <code class="bg-slate-100 px-2 py-0.5 rounded text-blue-700"><?= htmlspecialchars($backend_data['container_id'] ?? 'unknown') ?></code></p>
                    <?php else: ?>
                        <p class="text-rose-600 font-semibold">[ข้อควรระวัง] ไม่สามารถติดต่อ Backend API ได้</p>
                        <p class="text-slate-400">Error: <?= htmlspecialchars($error_message) ?></p>
                        <p class="text-amber-600">คำแนะนำ: ตรวจสอบว่าสั่ง <code class="bg-amber-50 px-1 py-0.5 rounded">docker compose up</code> ครบทั้ง 2 service หรือไม่</p>
                    <?php endif; ?>
                </div>
            </div>

        </div>

        <!-- Interactive Testing Section -->
        <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
            <h3 class="text-lg font-bold text-slate-900 mb-2"> ทดสอบการเชื่อมต่อข้าม Service (Service-to-Service Communication)</h3>
            <p class="text-sm text-slate-600 mb-6">พิมพ์ชื่อนิสิตเพื่อส่งคำขอจากหน้าเว็บ PHP ไปยัง Python Backend API ผ่าน Docker Network:</p>

            <form method="GET" action="" class="flex flex-col sm:flex-row gap-3">
                <input 
                    type="text" 
                    name="name" 
                    value="<?= htmlspecialchars($student_name) ?>" 
                    placeholder="พิมพ์ชื่อภาษาอังกฤษ (เช่น Somsak, Boonchoo)" 
                    class="flex-grow px-4 py-2.5 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-emerald-500 text-sm"
                    required
                >
                <button 
                    type="submit" 
                    class="bg-emerald-700 hover:bg-emerald-800 text-white font-semibold px-6 py-2.5 rounded-lg transition-colors text-sm shadow-sm"
                >
                    ยิง Request เข้า API
                </button>
                <?php if (!empty($student_name)): ?>
                    <a href="index.php" class="px-4 py-2.5 text-slate-500 hover:text-slate-700 text-sm text-center">ล้างค่า</a>
                <?php endif; ?>
            </form>

            <!-- API Result Display -->
            <?php if ($greeting_result !== null): ?>
                <div class="mt-6 p-4 rounded-lg bg-emerald-50 border border-emerald-200">
                    <p class="text-xs font-semibold uppercase tracking-wider text-emerald-700 mb-2">ผลลัพธ์ตอบกลับจาก Python FastAPI Backend:</p>
                    <div class="bg-slate-900 text-emerald-400 font-mono text-sm p-4 rounded-lg overflow-x-auto">
                        <pre><?= json_encode($greeting_result, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE) ?></pre>
                    </div>
                </div>
            <?php elseif (!empty($student_name) && !$backend_online): ?>
                <div class="mt-6 p-4 rounded-lg bg-rose-50 border border-rose-200 text-rose-700 text-sm">
                    [ไม่ผ่าน] การเรียก API ล้มเหลว เนื่องจากไม่สามารถติดต่อ Backend Container ได้
                </div>
            <?php endif; ?>
        </div>

    </main>

    <!-- Footer -->
    <footer class="bg-slate-900 text-slate-400 py-6 border-t border-slate-800 text-center text-xs">
        <p>ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์</p>
        <p class="mt-1">03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)</p>
    </footer>

</body>
</html>
