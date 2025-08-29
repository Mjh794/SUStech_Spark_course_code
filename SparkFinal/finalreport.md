# STA303 spark final report

## Task 1

### Background information

This task focus on building a generative answering system. The model used in the task is flan-t5-small text-to-text model and will be fine-tuned on SQuAD v2 dataset. Then the model is required to be deployed on Spark-NLP and answer the question from original validation set transfered by Kafka streaming service. Finally doing a research about RAG(Retrieval-Augmented Generation).

The first question is simple. After get to the data set ,  I decide to know some background information about SQuAD v2 dataset. The SQuAD stands for Stanford Question Answering Dataset. It is for reading comprehension. As for SQuAD v2 There are more than a hundred thousand questions and there are more than fifty thousand of questions in it with no answer.

Then I want to know better about models. T5(Text-to-Text-Transfer-Transformer) is a natural language processing model that based on transformer architecture. It is a powerful text-to-text model. Compared to T5, flan-t5 is finetuned on specific tasks and support various languages. In this project we focus on flan-t5.
 
### Q1

![Overview](image-2.png)

In this task, we need to convert the raw data set into the proper format that Flan-t5 model can take as inputs. Note that the SQuAD v2 data set have intentionally blank answer so we should not take them as missing value and remove them. There are two way to formulate the data output: one is mark the position that the answer appears in the context and the other one is simply give the answer through contextual information . Here flan-t5 model takes a string that contains question and context problem as input, and give a sentence (not a position that locates the answer). Using pandas dataframe API , it is easy to convert the raw data to json format data file shown as below:

![Convertion](image-1.png)

### Q2

After preparing the dataset , it is time to finetuned the flan-t5 model with the data.  The finetuned process is based on Hugging face library and Ray framework. 

![Basic procedure](MHCL.png)

* The model is load through 
* Main hyperparameters are learning rate as  1e-4  training epoch 3 and batch size 4
* Metric: ROUGE-1 F1 score

This finetuning task is finished by CPUs. ROUGE (Recall-Oriented Understudy for Gisting Evaluation) is based on the common tokens between normalized correct answers and predictions. There are different kinds of rouge like ROUGE-L (based on the longest common subsequence (LCS) between our model output and reference, i.e. the longest sequence of words (not necessarily consecutive, but still in order) that is shared between both. A longer shared sequence should indicate more similarity between the two sequences.) and ROUGE-s (allows us to add a degree of leniency to the n-gram matching performed with ROUGE-N and ROUGE-L. ROUGE-S is a skip-gram concurrence metric: this allows to search for consecutive words from the reference text that appear in the model output but are separated by one-or-more other words.) The training is stop manually after two and about a half hours.

### Q3

There are many questions encounter in this part. In the new server, kafka service is deployed and transfering data to the model deployed by spark nlp to give inferences via CPU. A essential point in this section is that JAR files have to be import properly. If we have corresponding JAR files in our local system, just add them to `config` whem building a spark session and do not forget to put the files into the proper directories. If we want the library to be downloaded , using the format like GroupId:name:versionID to install the jar files.  

![results from prediction](image-4.png)

### Q4

LLM often suffers from  hallucination, outdated knowledge, and non-transparent, untraceable reasoning processes. Therefore, RAG is designed to cope with the challenges. RAGs are with a huge externel knowledge base to reinforce its generation ability. Hence the basic RAG paradigm is as below :

* Index the documents into vectors to search for
* Retrieve top k related results to LLM
* Generate final results based on these knowledge

![Pipeline](image-3.png)

Take the above procedure of advanced RAG for an instance, the working pipeline is that firstly the documents in externel knowledge base is indexed into vectors through pretrained word-to-vector models. Knowledge base is built large enough to cover the needed knowledge answering the open-domain questions. In pre-retrieval progress , both document index and user's queries are improved through various ways. After retrieval , in post-retrieval progress, queries and results are effectively  integrated. Finally the refined prompt will be sent to LLM for generation of eventual output. 

![Advanced RAG system diagram](image.png)

## Task 2

### Strength and Niche

![SWOT](EECP.png)

**Strength** Ray's key strength lies in its ability to simplify and scale distributed computing and machine learning tasks. It provides a flexible and efficient framework for parallelization and distribution of tasks across multiple machines. The task-based programming model and the concept of actors make it easier for developers to manage distributed systems and handle complex computations. Ray's seamless integration with popular machine learning libraries further enhances its niche in the field of scalable machine learning applications.

**Niche** Ray, as a product, satisfies the need of a group of clients that work on AI and distributed computation. As for the products with similar Niche like Apache Spark , CIEL , MXNet and Tensorflow serving, Ray compete or cooperate with them. Ray create value on providing distributed computation to reinforcement learning tasks. Last but not the least, with the development of GPU and TPU and AI technology , Ray does have a lot space to enhanced.

### Detail description and analyses

Ray is a distributed computing platform that allows users to parallelize and scale their applications across distributed clusters. It provides a task-based programming model, where users define tasks as functions and Ray takes care of the underlying execution and scheduling. This abstraction simplifies parallel programming and enables users to focus on defining the logic of their tasks. Ray's actor model facilitates the management of state in distributed systems, enabling efficient communication and sharing of data between tasks.

### Future trend

With the coming of 'big data' age, distributed computation and scalable machine learning applications are expectd to grow rapidly in the near future. AI needs to interact with the environment very often and Ray will be just the product to provide related services and workload for more real-time interaction AI applications.

### The weakness

Ray is difficult to study. For a noob it will be difficult to get start with Ray since the previous knowledge is implictly large. Users need to understand the concepts of actors, tasks, and object stores, and be comfortable with distributed systems. Ray is hard to debug. Debugging distributed applications can be difficult, and Ray's distributed nature adds another layer of complexity. It can be hard to track down errors and understand the flow of execution across multiple nodes. So Ray is not that user-friendly.

ChatGPT performs badly on answering question about Ray-based tasks. This is less friendly to new users. Also , when I check the document of Ray I think their documents are not as well as the document of Pytorch.

### The threats

* Innovations of new framework. If Ray does not integrated or support the newest technology, it will lose competitiveness and users will tend to quit using Ray.
* The development of competiive products. If Ray does not perform better than other products in any aspect, it will be abandoned by mainstream.


### Learning from interview or public talk

Being one of the founders of Ray and also the co-founder and CEO of Anyscale , Robert Nishihara awares the rapid development of AI technology. Back in 2023 he said that the LLM era was about to get even more complex and data-intensive than it already is. The growth will appear both on the hardware front and application front. Anyscale is built on Ray, an open-source compute framework that Robert and his co-founders developed as PhD students at UC Berkeley. Under the guidance of Professor Ion Stoica, who also co-founded Conviva and Databricks, the team sought to make distributed computing broadly accessible. Anyscale was then launched as a fully managed platform for Ray, making even the toughest problems in distributed computing easy for developers to tackle.


## Task 3

### Question 1 What is the problem addressed in this paper？

With the development of artificial intelligence applications, new system requirements have emerged, including support for dynamic interaction, distributed training, and model deployment. The existing big data and deep learning frameworks cannot meet these new requirements, so the author proposes a new distributed system framework Ray. Ray's architecture includes the following inputs and outputs:

* User program
* Remote functions
* Metadata of tasks and objects

And Outputs:

* Task execution results
* Model prediction results
* Simulator outputs

In summary, Ray's architecture is designed to support the execution of dynamic task graphs, including the core components of AI applications such as training, inference, and simulation. It achieves high throughput and low latency to meet the performance requirements of these applications through global control storage, distributed scheduler, and distributed in-memory object storage.

### Question 2 Is this a new problem?

This question is a rather new question with great importance. Since the promise of AI is far broader than classical supervised learning. Emerging AI applications must increasingly operate in dynamic environments react to changes in the environemnt. In reinforcement learning task is a populat topic the RL task must be perform in a more difficult strict condition than that of traditional supervised learning. However, there is no single existing framework fall short of satisfying these new requirements for RL. Such as MapReduce , CIEL and TensorFlow they all have shortcomings. What's more, it will be untenable to simply stitching several existing systems together since these components are tight coupling. Thus, the proposal of Ray as a general-purpose cluster-computing framework that enables simulation,training and serving for RL applications is an important work. All in all, in the big data time the needs of implementing a system that support fine-grained computations, heterogeneity both in time and in resource usage, and dynamic execution.

### Question 3 What are the key related works and who are the key people working on this topic?

The paper tried to prove the following hypothesis: In the back ground of new AI application, constant learning  and interaction from environment is becoming more and more important. Ray is a generalized distributed clustering computation framework and can meet the latency , sclability , and fault tolerance requirements of modern reinforcement learning tasks.

### Question 4 What are the key related works and who are the key people working on this topic?

From introduction part we can learning that there are many systems and framework which serve the new generation AI application task.

* For bulk-synchronous parallel systems there are Apache spark, Mapreduce and Dryad.
* For distributed deep learning framework there are Tensorflow and MXNet.
* Model-serving systems such as TensorFlow Serving and Clipper.
* Akka is a implementation of the Actor model on the JVM.

### Question 5 What is the key of the proposed solution in the paper?

In the problem-solving solution of the paper, a distributed clustering computation framework Ray is proposed. Ray has implemented a unified programming interface that can express task parallelism and actor-based computation1. This unified programming model can better support dynamic task graphs and various heterogeneous distributed computing requirements.To meet performance requirements, Ray has adopted a distributed scheduler and distributed fault-tolerant storage to manage the system's control state, thereby achieving a highly scalable and fault-tolerant execution engine.In experiments, Ray has demonstrated the ability to scale to 1.8 million tasks per second and outperform specialized systems in several challenging reinforcement learning applications.

### Question 6 How are the experiments designed?

The experiments are designed to evaluate the mentioned questions. which basically about how Ray meet the challenging requirements and how does Ray compare to other specialized systems.(i.e what is Ray's advantage). Then distributed training , reinforcement learning application and simulation experiment are performed to verify whether Ray does well under evaluations.

### Question 7 What datasets are built/used for the quantitative evaluation? Is the code open sourced?

The experiments are run on the Amazon web services EC2 instances,msot of time using m4.16xlarge CPU instances and p3.16xlarge GPU instances. The specific datasets used is not mentioned since there is a variant experiments to test the different capabilities of Ray.  Instead, the experiments are conducted on different tasks (and data) to test and evaluate and compare Ray's performance to other frameworks. Other researchers can apply Ray on the same hardware and compared to frameworks to verify the results.

### Question 8 Is the scientific hypothesis well supported by evidence in the experiments?

The evaluation and hypothesis are sufficiently proved. Ray's low-latency scheduling and efficient distributed primitive implementation enable it to provide lower overhead on distributed primitives.Ray can match or outperform systems specifically designed for key RL workloads such as distributed training, model serving, and simulation according to the experiment. And Ray's flexible programming model and dynamic task graph execution engine make it easier to implement application-level optimizations, thereby achieving better performance than specialized systems on large-scale RL workloads (such as evolutionary strategies).

### Question 9 What are the contributions of the paper?

The paper propose a brand-new distributed clustering computation framework that can apply model training , simulation and serving for reinforcement learning. Previously, researchers and practitioners today build one-off systems for specialized RL applications. In experiments, Ray does better than the existing frameworks in specific tasks, which indicate that Ray is capable for distributed training and simulation and a more tight coupling  of combining training , inference and simulation in reinforcement learning application.

### Question 10 What should/could be done next?

This paper focus on reinforcement learning instead of classical supervise learning. Further exploration can be conducted on NLP, CV field to test and optimize Ray's performance on other AI applications.

What's more , collaborations among these framework will be meaningful since ray can not simply replace them in every fields.
