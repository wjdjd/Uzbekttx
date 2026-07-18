# Optimallashtirilgan XTTS pipeline
import numpy as np
from xtts_streaming_pipeline import StreamingTTSPipeline

pipeline = None
def init_pipeline():
    global pipeline
    pipeline = StreamingTTSPipeline(
        model_dir='xtts_onnx/',
        use_int8_gpt=True,
        num_threads_gpt=8
    )
print('Pipeline initialized')