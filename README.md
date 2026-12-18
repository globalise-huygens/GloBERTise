# GloBERTise: a bespoke encoder LLM for the Dutch East India Company (VOC) Archives

## Usage
This is a Transformer-based encoder Language Model pre-trained on the masked language modelling objective. It is a RoBERTa architecture. 
The model was pre-trained from scratch on Early Modern Dutch from the Dutch East India Company Archives, digitized with a Handwritten Text Recognition Module. There was no other data involved in pre-training.
The model can be used to further develop NLP technology to be used in software that supports research into the archive. In other words, the model can be fine-tuned for any NLP task, but it is built to be fine-tuned on tasks in the domain of Early Modern VOC Dutch. Download our model [here](https://huggingface.co/globalise/GloBERTise).

## Data
The data used for pre-training is publicly available on [Dataverse](https://datasets.iisg.amsterdam/dataset.xhtml?persistentId=hdl:10622/LVXSBW).
It comprises a little over 6GB in text data after pre-processing.

## Development
Four models were pre-trained.
There were two sets of parameter settings, varying in _num_training_steps_ and _num_warmup_steps_ which influence the optimizer settings (AdamW).
I pre-trained two seperate models per set of paramater settings in order to investgate stochasticity between initializations. 
For all four models, these were some of the most important parameter settings (static for all models)


| param    |    setting   |  
|------------------|--------------|
| learning rate            | 0.0003 |
| betas            | [ 0.9, 0.98] |
| weight_decay     | 0.01         | 
| num_train_epochs | 2            |  
| per_device_train_batch_size    | 40       | 
| gradient_accumulation_steps | 10         | 
| fp16 | true         | 



All parameter settings can be found per model on our [Huggingface](https://huggingface.co/globalise) (in files).


## Acknowledgements
The models were pre-trained on the Snellius HPC cluster, funded by Surf and developed within the GLOBALISE project, funded by NWO under project number 175.2019.003

## Code 
This code was repurposed from pre-training [MedRoBERTa.nl](https://github.com/cltl-students/verkijk_stella_rma_thesis_dutch_medical_language_model) 

## Evaluation
To evaluate the model on binary event detection, see [my other repo](https://github.com/globalise-huygens/GloBERTise-eval)

## More info

- [Models on Huggingface](https://huggingface.co/globalise) 
- [Presentation](https://docs.google.com/presentation/d/1gkg5hChWAMXA6mxfgFkkvIieWdj_17yKitwBkBNcJBo/edit?usp=sharing) comparing different models


## Publication

This model is presented and evaluated in "Language Models Lack Temporal Generalization and Bigger is Not Better" by Verkijk, Vossen & Sommerauer (2025) in Findings of the Association of Computational Linguistics, and is available here: https://aclanthology.org/2025.findings-acl.1060.pdf 

BibTeX:

@inproceedings{verkijk2025language,
  title={Language models lack temporal generalization and bigger is not better},
  author={Verkijk, Stella and Vossen, Piek and Sommerauer, Pia},
  booktitle={Findings of the Association for Computational Linguistics: ACL 2025},
  pages={20629--20637},
  year={2025}
}

