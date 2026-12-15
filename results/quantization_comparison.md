## Prompt 1
- Explain the difference between dense and sparse in 3 sentences.
## Expected Results 1
- Distinguishes lexical matching from semanitc embedding similarity.

## Prompt 2
- Solve the equation 3x^2 - 12x + 9 = 0. Show your steps.
## Expected Results 2
- Correct solutions: x = 1 and x = 3.

## Prompt 3
- Write a Python function that returns the second-largest distinct number in a list.
## Expected Results 3
- Correctly handles duplicates and identifies the second-largest distinct number.

## Prompt 4
- All squares are rectangles. Some rectangles are blue. Does this imply that some squares are blue? Explain why or why not.
## Expected Results 4
- No. The premises do not guarantee that any squares are blue.

## Prompt 5
- Explain how quantization reduces the memory requirements of a large language model in 3 sentences.
## Expected Results 5
- Explains lower numerical precision, reduced weight storage, and potential accuracy tradeoffs.


## Experimental Configuration
- Variable -> Setting 
- Model family -> Gemma 3 
- Parameter size -> 4B 
- Quantization levels -> Q4_K_M and Q8_0 
- Inference engine -> Ollama 
- GPU -> NVIDIA RTX 4070 
- Temperature -> 0 
- Context length -> 2048 tokens
- Maximum generated tokens -> 512 
- Random seed -> 42 
- Number of prompts -> 5 
- Start condition -> Warm start 
- GPU allocation -> 100% GPU (target) 
- Trials per prompt per model -> 1 


## Preliminary Findings
- The Q4_K_M quantization of Gemma 3 4B achieved an average generation rate of 80.72 tokens per second, compared to 53.06 tokens per second for Q8_0. This represents a 52.12% generation speed advantage for Q4_K_M.
- The average total response duration was 3.709 seconds for Q4_K_M and 7,224 seconds for Q8_0, representing a 48.65% reduction in response duration.
- both quantization levels achieved 100% core answer accuracy across the 5 test prompts. Increasing numerical precision did not produce an observable improvement in core answer correctness on this particular test set.
- These preliminary results suggest that Q4_K_M provides a more favorable inference speed-to-accuracy tradeoff for the tested tasks.

# Limitations
- Only 5 prompts were evaluated.
- Each prompt was only tested once per model.
- Answer correctness was evaluated manually.
- Response lengths varied between models.
- Some responses contained truncated supplementary explanations.
- GPU allocation and memory consumption have not yet been verified.
- The results do not establish that Q4_K_M and Q8_0 have equivalent accuracy across more complex tasks.


# Resource Comsumption
- Metric -> Q4_K_M -> Q8_0
- Paramater count -> 4B -> 4B
- Disk storage size (GB) -> Unknown -> Unknown
- Unloaded VRAM (MiB) -> Unknown -> 615
- Loaded VRAM (MiB) -> Unknown -> 6921
- Estimated VRAM consumption (MiB) -> Unknown -> 5306
- Estimated VRAM consumption (GiB) -> Unknown -> 5.182
- CPU/GPU allocation -> Unknown -> 100% GPU
- Context length (tokens) -> 2048 -> 2048

## Hardware Configuration
- GPU: NVIDIA RTX 4070
- Total VRAM: 8188 MiB
- System RAM: 31.7 GiB

## Memory Calculations
- Estimated VRAM consumption = Loaded VRAM = Unloaded VRAM
- VRAM consumption (GiB) =  consumption (MiB) / 1024
- Q4 VRAM reduction (%) = (Q8 consumption - Q4 consumption) / Q8 consumption * 100


## Final Conclusion
- The experiment compared two quantization levels of Gemma 3 4B while maintaining consistent inference settings and test prompts.
- Q4_K_M achieved approximately 52.12% faster token generation and 48.65% lower average response duration than Q8_0. Both models achieved 100% core answer accuracy across the 5 test prompts.
- Although Q8_0 uses higher numerical precision, it did not demonstrate an improvement in core answer correctness on the selected tasks.
- Based on the observed performance, Q4_K_M is the preferred quantization level for the tested workloads. However, a larger and more challenging evaluation dataset would be necessary to determine whether higher numerical precision gives us meaningful accuracy improvements on more complex tasks.