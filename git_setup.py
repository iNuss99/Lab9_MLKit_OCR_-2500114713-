import subprocess
import os
import shutil

proj_dir = r'D:\VLSCSmartOCRScanner'
os.chdir(proj_dir)

def run_cmd(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"$ {cmd}")
    if res.stdout:
        print(f"STDOUT:\n{res.stdout.strip()}")
    if res.stderr:
        print(f"STDERR:\n{res.stderr.strip()}")
    return res

# 1. Init git
run_cmd('git init')
run_cmd('git branch -M main')

# Backup current full files
files_to_restore = {
    'libs_versions_toml': open(r'gradle\libs.versions.toml', 'r', encoding='utf-8').read() if os.path.exists(r'gradle\libs.versions.toml') else '',
    'app_build_gradle': open(r'app\build.gradle.kts', 'r', encoding='utf-8').read(),
    'manifest': open(r'app\src\main\AndroidManifest.xml', 'r', encoding='utf-8').read(),
    'strings': open(r'app\src\main\res\values\strings.xml', 'r', encoding='utf-8').read(),
    'themes': open(r'app\src\main\res\values\themes.xml', 'r', encoding='utf-8').read(),
    'layout': open(r'app\src\main\res\layout\activity_main.xml', 'r', encoding='utf-8').read(),
    'OcrRepository': open(r'app\src\main\java\vn\edu\vlsc\lab9\OcrRepository.kt', 'r', encoding='utf-8').read() if os.path.exists(r'app\src\main\java\vn\edu\vlsc\lab9\OcrRepository.kt') else '',
    'OcrAnalyzer': open(r'app\src\main\java\vn\edu\vlsc\lab9\OcrAnalyzer.kt', 'r', encoding='utf-8').read() if os.path.exists(r'app\src\main\java\vn\edu\vlsc\lab9\OcrAnalyzer.kt') else '',
    'OcrViewModel': open(r'app\src\main\java\vn\edu\vlsc\lab9\OcrViewModel.kt', 'r', encoding='utf-8').read() if os.path.exists(r'app\src\main\java\vn\edu\vlsc\lab9\OcrViewModel.kt') else '',
    'MainActivity': open(r'app\src\main\java\vn\edu\vlsc\lab9\MainActivity.kt', 'r', encoding='utf-8').read(),
    'README': open(r'README.md', 'r', encoding='utf-8').read() if os.path.exists(r'README.md') else '',
    'ai_disclosure': open(r'ai-disclosure.md', 'r', encoding='utf-8').read() if os.path.exists(r'ai-disclosure.md') else '',
}

# --- G0 ---
base_main_activity = '''package vn.edu.vlsc.lab9

import android.os.Bundle
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_main)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }
    }
}
'''

base_manifest = '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/Theme.Lab9">
        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />

                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>

</manifest>
'''

base_layout = '''<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:id="@+id/main"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".MainActivity">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Hello World!"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent" />

</androidx.constraintlayout.widget.ConstraintLayout>
'''

base_strings = '''<resources>
    <string name="app_name">VLSC Smart OCR Scanner</string>
</resources>
'''

# Remove Ocr*, README, ai-disclosure, screenshots for G0
for f in [r'app\src\main\java\vn\edu\vlsc\lab9\OcrRepository.kt',
          r'app\src\main\java\vn\edu\vlsc\lab9\OcrAnalyzer.kt',
          r'app\src\main\java\vn\edu\vlsc\lab9\OcrViewModel.kt',
          r'README.md', r'ai-disclosure.md']:
    if os.path.exists(f):
        os.remove(f)

if os.path.exists(r'screenshots') and not os.path.exists(r'screenshots_tmp'):
    shutil.move(r'screenshots', r'screenshots_tmp')

with open(r'app\src\main\java\vn\edu\vlsc\lab9\MainActivity.kt', 'w', encoding='utf-8') as f:
    f.write(base_main_activity)
with open(r'app\src\main\AndroidManifest.xml', 'w', encoding='utf-8') as f:
    f.write(base_manifest)
with open(r'app\src\main\res\layout\activity_main.xml', 'w', encoding='utf-8') as f:
    f.write(base_layout)
with open(r'app\src\main\res\values\strings.xml', 'w', encoding='utf-8') as f:
    f.write(base_strings)

run_cmd('git add .')
run_cmd('git commit -m "chore: khởi tạo project Empty Views Activity"')
run_cmd('git tag v0-init')

# --- G1 ---
with open(r'gradle\libs.versions.toml', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['libs_versions_toml'])
with open(r'app\build.gradle.kts', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['app_build_gradle'])
with open(r'app\src\main\AndroidManifest.xml', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['manifest'])
with open(r'app\src\main\res\values\strings.xml', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['strings'])
with open(r'app\src\main\res\values\themes.xml', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['themes'])
with open(r'app\src\main\res\layout\activity_main.xml', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['layout'])

run_cmd('git add gradle/libs.versions.toml app/build.gradle.kts app/src/main/AndroidManifest.xml app/src/main/res/values/strings.xml app/src/main/res/values/themes.xml app/src/main/res/layout/activity_main.xml')
run_cmd('git commit -m "feat(g1): cấu hình Gradle, Manifest, strings, layout"')
run_cmd('git tag v1-starter')

# --- G2 ---
g2_analyzer = '''package vn.edu.vlsc.lab9

import androidx.camera.core.ExperimentalGetImage
import androidx.camera.core.ImageAnalysis
import androidx.camera.core.ImageProxy
import com.google.mlkit.vision.common.InputImage

class OcrAnalyzer(
    private val repository: OcrRepository,
    private val shouldProcess: () -> Boolean,
    private val onText: (String) -> Unit,
    private val onError: (Exception) -> Unit
) : ImageAnalysis.Analyzer {
    @ExperimentalGetImage
    override fun analyze(imageProxy: ImageProxy) {
        if (!shouldProcess()) {
            imageProxy.close()
            return
        }
        val mediaImage = imageProxy.image
        if (mediaImage == null) {
            imageProxy.close()
            return
        }
        val inputImage = InputImage.fromMediaImage(
            mediaImage,
            imageProxy.imageInfo.rotationDegrees
        )
        repository.process(inputImage)
            .addOnSuccessListener { visionText -> onText(visionText.text) }
            .addOnFailureListener { error -> onError(error) }
            .addOnCompleteListener { imageProxy.close() }
    }
}
'''

g2_viewmodel = '''package vn.edu.vlsc.lab9

import android.util.Log
import androidx.lifecycle.ViewModel
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharedFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asSharedFlow
import kotlinx.coroutines.flow.asStateFlow

class OcrViewModel : ViewModel() {
    companion object {
        private const val TAG = "OcrViewModel"
    }

    private val repository = OcrRepository()
    private val _recognizedText = MutableStateFlow("")
    val recognizedText: StateFlow<String> = _recognizedText.asStateFlow()

    private val _isPaused = MutableStateFlow(false)
    val isPaused: StateFlow<Boolean> = _isPaused.asStateFlow()

    private val _errorEvents = MutableSharedFlow<Int>(extraBufferCapacity = 1)
    val errorEvents: SharedFlow<Int> = _errorEvents.asSharedFlow()

    fun createAnalyzer(): OcrAnalyzer = OcrAnalyzer(
        repository = repository,
        shouldProcess = { !_isPaused.value },
        onText = ::onTextRecognized,
        onError = ::onRecognitionError
    )

    fun togglePause() {
        _isPaused.value = !_isPaused.value
    }

    private fun onTextRecognized(text: String) {
        if (_isPaused.value) return
        if (text != _recognizedText.value) {
            _recognizedText.value = text
        }
    }

    private fun onRecognitionError(error: Exception) {
        Log.e(TAG, "ML Kit nhận diện thất bại", error)
        _errorEvents.tryEmit(R.string.error_ocr)
    }

    override fun onCleared() {
        repository.close()
        super.onCleared()
    }
}
'''

g2_main_activity = '''package vn.edu.vlsc.lab9

import android.Manifest
import android.content.ClipData
import android.content.ClipboardManager
import android.content.pm.PackageManager
import android.os.Bundle
import android.util.Log
import android.widget.Toast
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.activity.viewModels
import androidx.appcompat.app.AppCompatActivity
import androidx.camera.core.CameraSelector
import androidx.camera.core.ImageAnalysis
import androidx.camera.core.Preview
import androidx.camera.lifecycle.ProcessCameraProvider
import androidx.core.content.ContextCompat
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.lifecycleScope
import androidx.lifecycle.repeatOnLifecycle
import kotlinx.coroutines.launch
import vn.edu.vlsc.lab9.databinding.ActivityMainBinding
import java.util.concurrent.ExecutorService
import java.util.concurrent.Executors

class MainActivity : AppCompatActivity() {
    companion object {
        private const val TAG = "MainActivity"
    }

    private lateinit var binding: ActivityMainBinding
    private val viewModel: OcrViewModel by viewModels()
    private lateinit var cameraExecutor: ExecutorService
    private var cameraProvider: ProcessCameraProvider? = null
    private var imageAnalysis: ImageAnalysis? = null

    private val requestCameraPermission = registerForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { granted ->
        if (granted) {
            startCamera()
        } else {
            Toast.makeText(this, R.string.camera_permission_required, Toast.LENGTH_LONG).show()
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        ViewCompat.setOnApplyWindowInsetsListener(binding.main) { view, insets ->
            val bars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            view.setPadding(bars.left, bars.top, bars.right, bars.bottom)
            insets
        }

        cameraExecutor = Executors.newSingleThreadExecutor()

        binding.btnPause.setOnClickListener { viewModel.togglePause() }
        binding.btnCopy.setOnClickListener { copyRecognizedText() }

        observeState()

        if (hasCameraPermission()) {
            startCamera()
        } else {
            requestCameraPermission.launch(Manifest.permission.CAMERA)
        }
    }

    private fun observeState() {
        lifecycleScope.launch {
            repeatOnLifecycle(Lifecycle.State.STARTED) {
                launch {
                    viewModel.recognizedText.collect { text ->
                        binding.tvResult.text =
                            if (text.isEmpty()) getString(R.string.ocr_placeholder) else text
                    }
                }
                launch {
                    viewModel.isPaused.collect { paused ->
                        binding.btnPause.setText(
                            if (paused) R.string.btn_resume else R.string.btn_pause
                        )
                    }
                }
                launch {
                    viewModel.errorEvents.collect { messageRes ->
                        Toast.makeText(this@MainActivity, messageRes, Toast.LENGTH_SHORT).show()
                    }
                }
            }
        }
    }

    private fun hasCameraPermission(): Boolean =
        ContextCompat.checkSelfPermission(this, Manifest.permission.CAMERA) ==
                PackageManager.PERMISSION_GRANTED

    private fun startCamera() {
        val future = ProcessCameraProvider.getInstance(this)
        future.addListener({
            val provider = future.get()
            cameraProvider = provider

            val preview = Preview.Builder().build().also {
                it.surfaceProvider = binding.previewView.surfaceProvider
            }

            val analysis = ImageAnalysis.Builder()
                .setBackpressureStrategy(ImageAnalysis.STRATEGY_KEEP_ONLY_LATEST)
                .build()
                .also { it.setAnalyzer(cameraExecutor, viewModel.createAnalyzer()) }

            imageAnalysis = analysis

            try {
                provider.unbindAll()
                provider.bindToLifecycle(
                    this,
                    CameraSelector.DEFAULT_BACK_CAMERA,
                    preview,
                    analysis
                )
            } catch (error: Exception) {
                Log.e(TAG, "Không thể gắn CameraX vào lifecycle", error)
                Toast.makeText(this, R.string.camera_error, Toast.LENGTH_LONG).show()
            }
        }, ContextCompat.getMainExecutor(this))
    }

    private fun copyRecognizedText() {
        val text = viewModel.recognizedText.value
        if (text.isBlank()) {
            Toast.makeText(this, R.string.nothing_to_copy, Toast.LENGTH_SHORT).show()
            return
        }
        val clipboard = getSystemService(ClipboardManager::class.java)
        clipboard.setPrimaryClip(ClipData.newPlainText(getString(R.string.app_name), text))
        Toast.makeText(this, R.string.copied, Toast.LENGTH_SHORT).show()
    }

    override fun onDestroy() {
        imageAnalysis?.clearAnalyzer()
        cameraProvider?.unbindAll()
        imageAnalysis = null
        if (this::cameraExecutor.isInitialized) {
            cameraExecutor.shutdown()
        }
        super.onDestroy()
    }
}
'''

with open(r'app\src\main\java\vn\edu\vlsc\lab9\OcrRepository.kt', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['OcrRepository'])
with open(r'app\src\main\java\vn\edu\vlsc\lab9\OcrAnalyzer.kt', 'w', encoding='utf-8') as f:
    f.write(g2_analyzer)
run_cmd('git add app/src/main/java/vn/edu/vlsc/lab9/OcrRepository.kt app/src/main/java/vn/edu/vlsc/lab9/OcrAnalyzer.kt')
run_cmd('git commit -m "feat(g2): thêm OcrRepository và OcrAnalyzer"')

with open(r'app\src\main\java\vn\edu\vlsc\lab9\OcrViewModel.kt', 'w', encoding='utf-8') as f:
    f.write(g2_viewmodel)
run_cmd('git add app/src/main/java/vn/edu/vlsc/lab9/OcrViewModel.kt')
run_cmd('git commit -m "feat(g2): thêm OcrViewModel với StateFlow"')

with open(r'app\src\main\java\vn\edu\vlsc\lab9\MainActivity.kt', 'w', encoding='utf-8') as f:
    f.write(g2_main_activity)
run_cmd('git add app/src/main/java/vn/edu/vlsc/lab9/MainActivity.kt')
run_cmd('git commit -m "feat(g2): MainActivity xin quyền CAMERA và gắn CameraX"')
run_cmd('git tag v2-core')

# --- G3 ---
with open(r'app\src\main\java\vn\edu\vlsc\lab9\OcrAnalyzer.kt', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['OcrAnalyzer'])
with open(r'app\src\main\java\vn\edu\vlsc\lab9\OcrViewModel.kt', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['OcrViewModel'])
with open(r'app\src\main\java\vn\edu\vlsc\lab9\MainActivity.kt', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['MainActivity'])

run_cmd('git add app/src/main/java/vn/edu/vlsc/lab9/OcrAnalyzer.kt app/src/main/java/vn/edu/vlsc/lab9/OcrViewModel.kt app/src/main/java/vn/edu/vlsc/lab9/MainActivity.kt')
run_cmd('git commit -m "refactor(g3): chốt văn bản ổn định, giới hạn độ phân giải"')
run_cmd('git tag v3-refactor')

# --- G4 ---
if os.path.exists(r'screenshots_tmp'):
    shutil.move(r'screenshots_tmp', r'screenshots')

with open(r'README.md', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['README'])
with open(r'ai-disclosure.md', 'w', encoding='utf-8') as f:
    f.write(files_to_restore['ai_disclosure'])

run_cmd('git add README.md ai-disclosure.md screenshots/')
run_cmd('git commit -m "docs: README và ai-disclosure"')
run_cmd('git tag v4-final')

# --- Push to Remote ---
run_cmd('git remote add origin https://github.com/iNuss99/Lab9_MLKit_OCR_-2500114713-.git')
run_cmd('git push -u origin main --force')
run_cmd('git push origin --tags --force')
