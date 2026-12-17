Supervised fine-tuning adapts a pretrained language model using examples of deisred inputs and outputs.

The model minimizes cross-entropy loss to increase the probability of generating the expected response tokens.

Workflow:
Pretrained Model + Instruction/Response Dataset -> Supervised Training -> Fine-Tuned Model

Unlike RAG, SFT modifies trainable parameters rather than supplying external evidence during inference.


## Low-Rank Adaptation (LoRA)
LoRA is a parameter-efficient fine-tuning technique that freezes the pretrained model weights and trains small low-rank adapter matrices.

Instead of directly updating a weight matrix W, LoRA represents the weight update as:
- Delta W = BA
- for W of shape (m, n), A has shape (r, n) and B has shape (m, r), where r is the adapter rank.

Full fine-tuning requires m * n trainable parameters, while loRA requires r * (m + n) trainable parameters for the adapted weight matrix.

For 4096 x 4096 weight matrix with rank 8:
- Full fine-tuning 16,777,216 trainable parameters.
- LoRA: 65,536 trainable parameters.
- Parameter reduction: 99.61%

Workflow: 
Pretrained Model -> Freeze Base Weights -> Add Low-Rank Adapters -> Train Adapters -> Adapted Model

LoRA reduces training memory and checkpoint size without requiring updates to the original weights.


## Quantized Low-Rank Adaptation (QLoRA)
QLoRA combines quantization with low-rank adaptation to reduce memory requirements during fine-tuning.

The pretrained model weights are quantized and frozen, while small low-rank adapter matrices are trained at higher precision.

The forward transformation is: y = D(W_q)x + (alpha / r)BAx, where W_q represents the quantized base weights and D represents dequantization.

QLoRA reduces memory consumption through:
- Quantized base model weights.
- Fewer trainable parameters.
- Reduced gradient and optimizer memory.
- Double quantization.
- Paged optimizers.

The original QLoRA method uses 4-bit NormalFloat(NF4) quantization.

Workflow:
Pretrained Model -> Quantize Base Weights -> Freeze Base Weights -> Add Low-Rank Adapters -> Train Adapters -> Adapted Model

Unlike ordinary LoRA, QLoRA also reduces the memory required to store the frozen base model.


## GGUF and AWQ

### GGUF (GGML Universal File Format)
- GGUF is a binary file format to store model weights, architecture information, tokenizer data, and other metadata for inference.
- GGUF supports multiple numerical representations, including F16, Q8_0, Q4_K_M.
- Common inference runtimes include Ollama and llama.cpp.

Workflow:
Pretrained Model -> Convert to GGUF -> Quantize Weights -> Load Model into Compatible Runtime -> Inference

### AWQ (Activation-aware Weight Quantization)
- AWQ is a post-training quantization method that uses activation statistics to identify important weight channels and reduce quantization error.
- AWQ typically uses 4-bit weight quantization with higher-precision activations.

Workflow:
Pretrained Model -> Analyze Calibration Activations -> Determine Scaling Factors -> Quantize Weights -> Compatible Inference Runtime -> Inference


## Key Distinction
- GGUF is a model file format, while AWQ is a quantization method.
- QLoRA reduces memory requirements during training whereas GGUF and AWQ are primarily associated with model deployment and inference.


## Chat Templates
A chat template defines how structured conversation messages are converted into the input format exxpected by a language model.

Chat templates identify message roles, message boundaries, and the beginning of assistnat generation using model-specific formatting and special tokens.

Common message roles include:
- System 
- User
- Assistant
- Tool

Different model families may require different chat templates.

Workflow:
Structured Messages -> Apply Chat Template -> Tokenization -> Token Embeddings -> Transformer
-> Logits -> Softmax -> Probabilities -> Token Selection


## Summary of Distinctions
### Concept, Category, and Purpose
- SFT -> Training Approach -> Learn desired responses from supervised examples
- LoRA -> Fine-tuning technique -> Train low-rank adapters weights
- QLoRA -> Fine-tuning technique -> Train adapters with a quantized base model
- GGUF -> File format -> Store models for efficient deployment
- AWQ -> Quantization method -> Reduce weight precision while preserving accuracy
- Chat Templates -> Input formatting -> Format messages for model inference


## Overall Workflow
Pretrained Model
- Optional SFT using LoRA or QLoRA
- Adapted Model
- Deployment Preparation
- Inference Runtime
- Apply Chat Template to Messages
- Tokenization
- Response Generation


## Conclusion
- SFT, LoRA, and QLoRA are associated with model training and adaptation.
- GGUF and AWQ are primarily associated with model storage, quantization, and deployment.
- Chat templates determine how converation messages are formatted before inference.
- These concepts address different aspects of the language model lifecycle and can be used together.