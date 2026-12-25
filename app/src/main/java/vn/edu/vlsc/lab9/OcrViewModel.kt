package vn.edu.vlsc.lab9

import android.util.Log
import androidx.lifecycle.ViewModel
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharedFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asSharedFlow
import kotlinx.coroutines.flow.asStateFlow

/**
 * ViewModel xử lý OCR với tính năng Ổn định chuỗi, Quét 1 lần (single-scan) và Tạm dừng.
 */
class OcrViewModel : ViewModel() {
    companion object {
        private const val TAG = "OcrViewModel"
        const val STABLE_FRAMES_REQUIRED = 3
    }

    private val repository = OcrRepository()
    private val _recognizedText = MutableStateFlow("")
    val recognizedText: StateFlow<String> = _recognizedText.asStateFlow()

    private val _isPaused = MutableStateFlow(false)
    val isPaused: StateFlow<Boolean> = _isPaused.asStateFlow()

    private val _errorEvents = MutableSharedFlow<Int>(extraBufferCapacity = 1)
    val errorEvents: SharedFlow<Int> = _errorEvents.asSharedFlow()

    private var candidateText: String? = null
    private var candidateStreak = 0

    private var isSingleScanMode = false

    fun createAnalyzer(): OcrAnalyzer = OcrAnalyzer(
        repository = repository,
        shouldProcess = { !_isPaused.value || isSingleScanMode },
        isSingleScanRequested = { isSingleScanMode },
        onText = ::onTextRecognized,
        onError = ::onRecognitionError
    )

    fun togglePause() {
        isSingleScanMode = false
        val nowPaused = !_isPaused.value
        _isPaused.value = nowPaused
        if (!nowPaused) {
            resetCandidate()
        }
    }

    fun requestSingleScan() {
        _isPaused.value = false
        isSingleScanMode = true
        resetCandidate()
    }

    private fun onTextRecognized(text: String) {
        if (_isPaused.value && !isSingleScanMode) return

        if (isSingleScanMode) {
            if (text.isNotBlank()) {
                _recognizedText.value = text
                _isPaused.value = true
                isSingleScanMode = false
            }
            return
        }

        if (text == candidateText) {
            if (candidateStreak < STABLE_FRAMES_REQUIRED) candidateStreak++
        } else {
            candidateText = text
            candidateStreak = 1
        }
        if (candidateStreak >= STABLE_FRAMES_REQUIRED && text != _recognizedText.value) {
            _recognizedText.value = text
        }
    }

    private fun resetCandidate() {
        candidateText = null
        candidateStreak = 0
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
