# How Transformers Generate Text
A transformer language model generates text by predicting one token at a time.

The overall process can be summarized as:
Text -> Tokens -> Token IDs -> Embeddings -> Transformers -> Logits -> Next-token prediction -> Repeat -> Generated text

The central idea is:
Input text -> Model predicts one next token -> Add that token to the text -> Run again -> Predict another token -> Repeat


## Tokens and Embeddings
The first step is to break the input text into tokens. Tokens are pieces of text that the model processes. Each token is assigned a token ID from the model's vocabulary.

Token IDs are then converted into embeddings. An embedding is a vector of numbers that gives the neural network a numerical representation of each token.

The process is:
Text -> Tokens -> Token IDs -> Embeddings


## Self-Attention
Self-attention allows each token to use information from other relevant tokens in the context.

Each token embedding is transformed into three vectors:
- Query (Q): represents what information the token is looking for.
- Key (K): represents what information the token can be matched with.
- Value (V): represents the information the token provides.

The Query and Key vectors are compared using a dot product. A larger dot product generally represents greater learned alignment or relevance between the Query and Key.

The self-attention process is:
Embeddings -> Q,K,V -> Q @ K.T -> Attention Scores -> Causal Mask -> Softmax -> Attention Weights -> Attention Weights @ V -> Context-Aware Representations


## Multi-Head Attention
Multi-head attention runs multiple self-attention heads in parallel. Each attention head has its own Query, Key, and Value transformations.

Because each head has its own learned parameters, different heads can learn to focus on different relationships between tokens. For example, one head might learn useful nearby relationships while another might learn longer range relationships.

Each head produces its own context-aware representations. The outputs from the different heads are then concatenated to create one combined representation.

The process is:
Embeddings -> Multiple Attention Heads -> Context-Aware Representations from Each Head -> Concatenate -> Multi-Head Attention Output


## Transformer Blocks
A transformer block combines multi-head attention with additional neural network components. Multi-head attention allows tokens to gather relevant information from other tokens, while the feed-forward network further processes each token's representation.

Transformer blocks also use residual connections and layer normalization to help information flow through the network and make training more stable.

A simplified workflow is:
Input Embeddings -> Multi-Head Attention -> Feed-Forward Network -> Output Representations

A transformer model stacks multiple transformer blocks so that token representations can be processed and refined repeatedly.


## Area That Is Still Unclear
One area I still want to understand better is how different attention heads learn to focus on different relationships between tokens during training.

Although I understand that each head has its own Query, Key, and Value transformations, I want to understand how training adjusts those parameters to learn useful attention patterns.