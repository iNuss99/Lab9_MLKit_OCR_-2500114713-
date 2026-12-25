package vn.edu.vlsc.lab9

import android.os.SystemClock
import androidx.camera.core.ExperimentalGetImage
import androidx.camera.core.ImageAnalysis
import androidx.camera.core.ImageProxy
import com.google.mlkit.vision.common.InputImage

/**
 * Chuyển ImageProxy -> InputImage -> TextRecognizer.
 * Tích hợp throttle 1000 ms để giảm tải CPU/pin.
 */
class OcrAnalyzer(
    private val repository: OcrRepository,
    private val shouldProcess: () -> Boolean,
    private val isSingleScanRequested: () -> Boolean,
    private val onText: (String) -> Unit,
    private val onError: (Exception) -> Unit
) : ImageAnalysis.Analyzer {
    companion object {
        private const val THROTTLE_MS = 1000L
    }

    private var lastProcessedTimeMs = 0L

    @ExperimentalGetImage
    override fun analyze(imageProxy: ImageProxy) {
        if (!shouldProcess()) {
            imageProxy.close()
            return
        }

        val now = SystemClock.elapsedRealtime()
        val isSingleScan = isSingleScanRequested()

        // Bỏ qua khung nếu chưa đủ 1000 ms kể từ lần nhận diện trước (trừ trường hợp Quét 1 lần)
        if (!isSingleScan && (now - lastProcessedTimeMs < THROTTLE_MS)) {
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
            .addOnSuccessListener { visionText ->
                lastProcessedTimeMs = SystemClock.elapsedRealtime()
                onText(visionText.text)
            }
            .addOnFailureListener { error -> onError(error) }
            .addOnCompleteListener { imageProxy.close() }
    }
}
