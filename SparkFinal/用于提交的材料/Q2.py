from transformers import AutoTokenizer,AutoModelForCausalLM,Trainer,TrainingArguments,AutoModelForSeq2SeqLM
from datasets import load_from_disk , ClassLabel,Sequence
from datasets import Dataset
import evaluate
import json
import os
from ray.air.config import ScalingConfig, RunConfig, CheckpointConfig
import ray.train.huggingface.transformers
from ray.train import ScalingConfig
from ray.train.torch import TorchTrainer

def train_func():
    def read_json(file_path):
        input_list = []
        output_list = []
        with open(file_path,'r',encoding='utf-8') as f:
            data = json.load(f)
            for i in data:
                input_list.append(i['input'])
                output_list.append(i['output'])
            ans = {'input':input_list,'output':output_list}    
        #for i in data:
           # ans[]
        return ans
    def preprocess_function(examples):
        inputs = tokenizer(examples['input'],padding='max_length',truncation=True,max_length=512,return_tensors='pt')
        targets = tokenizer(examples['output'],padding='max_length',truncation=True,max_length=512,return_tensors='pt')
        inputs['labels'] = targets['input_ids']
        return inputs


    path1 = "/data/lab/Project2/train_set.json"
    vpath = "/data/lab/Project2/validation_set.json"

    train_data = read_json(path1)
    vali_data = read_json(vpath)
    #print(len(train_data))
    train_dataset = Dataset.from_dict(train_data)
    eva_dataset = Dataset.from_dict(vali_data)
    tokenizer = AutoTokenizer.from_pretrained('/data/lab/Project2/flan-t5-small')
    model = AutoModelForSeq2SeqLM.from_pretrained('/data/lab/Project2/flan-t5-small')
    train_dataset = train_dataset.map(preprocess_function,batched=True)
    eva_dataset = eva_dataset.map(preprocess_function,batched=True)
    training_args = TrainingArguments(output_dir="./results",
                                      evaluation_strategy="epoch",
                                      per_device_train_batch_size=4,
                                      per_device_eval_batch_size=4,
                                      num_train_epochs=3,
                                      learning_rate=1e-4,
                                      save_steps=100)
   #                                      gradient_accumulation_steps=8,
    metric = evaluate.load("/data/lab/Project2/evaluate/evaluate/squad_v2")
    
    def compute_metrics(pred):
        labels = pred.label_ids
        preds = pred.predictions.argmax(-1)
    # Calculate your metrics using 'metric'
        results = metric.compute(predictions=preds, references=labels)
        return results
    
    

    trainer = Trainer(model=model,args=training_args,train_dataset=train_dataset,eval_dataset=eva_dataset,compute_metrics=compute_metrics)
    
    callback = ray.train.huggingface.transformers.RayTrainReportCallback()
    trainer.add_callback(callback)
    trainer = ray.train.huggingface.transformers.prepare_trainer(trainer)
    trainer.train()
    trainer.save_model('/data/lab/Project2/')
    
    
    



if __name__ == "__main__":
    
    print('initializing...')
    import ray
    ray.init(address='auto')
    scaling_config = ScalingConfig(num_workers=2,use_gpu=False,resources_per_worker={"CPU": 40})
    trainer = TorchTrainer(train_func,
            scaling_config=scaling_config,
            run_config=RunConfig(
            checkpoint_config=CheckpointConfig(num_to_keep=2),
            stop={"time_total_s":7200}))
    results = trainer.fit()