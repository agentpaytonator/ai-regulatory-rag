Local Model Benchmark -- Gemma 3 4B

## Objective
- Run a small local language model and evaluate it hardware requirements, memory consumption, and inference performance.


## Hardware and Environment
### Component and Specification
- GPU -> NVIDIA GeForce RTX 4070
- Available VRAM -> 8 GB
- Operating system -> Windows
- Inference engine -> Ollama
- System RAM -> 32 GB (31.7 GB usable)


## Model Specifications
### Specification and Value
- Model name -> gemma3:4b
- Model family -> Gemma 3
- Parameter size -> 3.9 B
- Quantization -> Q4_K_M
- Disk storage size -> 3.3 GB
- Context length -> 131072
- Embedding length -> 2560


## Memory Usage
### Metric and Observed Value
- Loaded VRAM usage: 4538 MiB
- Unloaded VRAM usage: 776 MiB
- Estimated model VRAM consumption: 3762 MiB
- Loaded RAM usage: 17.689 GiB
- Unloaded RAM usage: 17.89 GiB
- Estimated additional RAM consumption: -0.201 GiB
- CPU/GPU allocation: 100% GPU


## Test Prompt
- Explain the difference between dense and sparse retrieval in three sentences.

## Inference Performance
### Metric, Cold Start, and Warm Start
- Total duration -> 4.609s -> 4.419s
- Load duration -> 3.422s -> 3.307s
- Prompt token count -> 23 tokens -> 23 tokens
- Prompt evaluation rate -> 161.45 tokens/sec -> 237.71 tokens/sec
- Generated token count -> 73 tokens -> 71 tokens
- Generation duration -> 1.024s -> 999.789 ms
- Generation rate (tokens/sec) -> 71.27 tokens/sec -> 71.01 tokens/sec


## Key Takeaways
- Smaller language models generally require fewer computational resources than larger models.
- Quantization reduces model weight storage and memory requirements by using lower numerical precision.
- GPU acceleration can improve inference performance.
- Keeping a model loaded in memory can reduce subsequent response times.
- Generation speed and total response time measure different aspects of inference performance.

## Limitations
- Only one Gemma model and quantization configuration were tested.
- Memory measurements are approximate because other processes consume system resources.
- Performance may vary depending on prompt length, context length, and generated output count.
- Model accuracy was not systematically evaluated.


## Conclusion
Gemma 3 4B was successfully run locally using Ollama. This experiment gives a baseline for understanding local model inference, hardware requirements, quantization, and computational tradeoffs. The existing RAG pipeline continues to use Qwen2.5 7B.