print("Script started ", flush=True)

import ollama

print("Ollama imported successfully ", flush=True)

# Models with different quantization levels.
models = [
    "gemma3:4b",
    "gemma3:4b-it-q8_0"
]

# Same 5 prompts for both models.
prompts = [
    "Explain the difference between dense and sparse retrieval in 3 sentences.",

    "Solve the equation 3x^2 - 12x + 9 = 0. Show your steps.",

    "Write a Python function that returns the second-largest distinct number in a list.",

    "All squares are rectangles. Some rectangles are blue. Does this imply that some squares are blue? Explain why or why not.",

    "Explain how quantization reduces the memory requirements of a large language model in 3 sentences."
]

# Keep inference settings constant
options = {
    "temperature": 0,
    "num_ctx": 2048,
    "num_predict": 512,
    "seed": 42
}

def benchmark_model(model):
    print("\n" + "=" * 60)
    print("Model: ", model)

    # Warm up the model before collecting measurements.
    ollama.chat(
        model=model,
        messages=[
            {"role": "user", "content": "Hello."}
        ],
        options=options,
        keep_alive="10m"
    )

    # Run each of the 5 prompts.
    for i, prompt in enumerate(prompts, start=1):
        response = ollama.chat(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            options=options,
            keep_alive="10m"
        )

        # Extract the generated answer
        answer = response["message"]["content"]

        # Convert nanoseconds to seconds
        total_duration = response["total_duration"] / 10**9
        load_duration = response["load_duration"] / 10**9
        generation_duration = response["eval_duration"] / 10**9

        # Extract token counts
        prompt_tokens = response["prompt_eval_count"]
        generated_tokens = response["eval_count"]

        # Calculate generation speed
        generation_rate = generated_tokens / generation_duration

        # Display benchmark results
        print("\n" + "-" * 60)
        print("Prompt number: ", i)
        print("Prompt: ", prompt)
        print("\nAnswer: ", answer)
        print("\nTotal duration: ", round(total_duration, 3), "s")
        print("Load duration: ", round(load_duration, 3), "s")
        print("Generation rate: ", round(generation_rate, 2), "tokens/sec")

    # Unload the model before benchmarking the next one.
    ollama.generate(model=model, keep_alive=0)

if __name__ == "__main__":
    for model in models:
        benchmark_model(model)