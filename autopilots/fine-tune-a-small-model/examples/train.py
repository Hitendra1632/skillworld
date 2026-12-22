"""QLoRA fine-tune (needs a GPU with torch, transformers, peft, trl, bitsandbytes, datasets). NOT RUN in this example.
Accept the base model licence and sign in with `hf auth login` first. Uploads nothing."""
import json, torch
from datasets import load_dataset
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, set_seed
from trl import SFTConfig, SFTTrainer

BASE, SEED = "meta-llama/Llama-3.1-8B-Instruct", 3407
set_seed(SEED)
tok = AutoTokenizer.from_pretrained(BASE)
model = AutoModelForCausalLM.from_pretrained(BASE, device_map="auto", quantization_config=BitsAndBytesConfig(
    load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.bfloat16))
SYSTEM = json.loads(open("train.jsonl").readline())["messages"][0]["content"]
TEST = [json.loads(l) for l in open("eval-set.jsonl")]

def predict(m, path):
    with open(path, "w") as out:
        for r in TEST:
            msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": f"Message: {r['input']}\nLabel:"}]
            ids = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True).to(m.device)
            gen = m.generate(**ids, max_new_tokens=5, do_sample=False)
            out.write(json.dumps({"id": r["id"], "prediction": tok.decode(gen[0][ids["input_ids"].shape[1]:], skip_special_tokens=True)}) + "\n")

predict(model, "base-gpu-predictions.jsonl")   # base model in the same setup as the tuned one
# prompt/completion form so only the label is trained on
data = load_dataset("json", data_files="train.jsonl", split="train").map(
    lambda r: {"prompt": r["messages"][:2], "completion": r["messages"][2:]}, remove_columns=["messages"])
trainer = SFTTrainer(model=model, processing_class=tok, train_dataset=data,
    peft_config=LoraConfig(r=16, lora_alpha=32, target_modules="all-linear", task_type="CAUSAL_LM"),
    args=SFTConfig(output_dir="adapter", num_train_epochs=3, per_device_train_batch_size=4, learning_rate=2e-4,
                   seed=SEED, logging_steps=5, report_to=[], push_to_hub=False))
trainer.train()
trainer.save_model("adapter")
model.eval()
predict(model, "tuned-predictions.jsonl")
