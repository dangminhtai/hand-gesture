Chapter 7. Pattern Recognition
(Digital Image Processing)
PGS.TS. Hoàng Văn Dũng
Email: dunghv@hcmute.edu.vn
Faculty of Information Technology


ISLab- Intelligent Systems Laboratory
Outline
Introduction 
1
Support Vector Machine
2
Deep Neural Network
4
Neural Network
3


ISLab- Intelligent Systems Laboratory
Example


ISLab- Intelligent Systems Laboratory
Introduction
•
Patterns and Pattern Classes
– Patterns and features
– Pattern classes: a pattern class is a family of patterns that share some common properties
– Pattern recognition: to assign patterns to their respective classes
– Three common pattern arrangements used in practices are
• Vectors
• Strings 
• Trees


ISLab- Intelligent Systems Laboratory
Introduction
•Patterns and Pattern Classes Vector Example


ISLab- Intelligent Systems Laboratory
Introduction
• Here is another example of pattern vector generation.
• In this case, we are interested in different types of noisy shapes.
Patterns and Pattern Classes
Another Vector Example


ISLab- Intelligent Systems Laboratory
Introduction
• String descriptions adequately generate patterns of objects and other entities 
whose structure is based on relatively simple connectivity of primitives, usually 
associated with boundary shape.
Patterns and Pattern Classes
String Example


ISLab- Intelligent Systems Laboratory
Outline
Introduction 
1
Support Vector Machine
2
Deep Neural Network
4
Neural Network
3


ISLab- Intelligent Systems Laboratory
Support Vector Machine (SVM)
• Input: D={(xi,yi)| xp, yi{-1,1}}, i=1,..N, N is a number of 
examples.
• Objective: How to classify these points by linearly separable function in order to minimum 
error rate. 
+
+
+
+ +
+
+
-
-
-
-
-
-
-
-
𝑥1
𝑥2


ISLab- Intelligent Systems Laboratory
Support Vector Machine (SVM)
• Find hyper-plane that divides the points having yi = 1 from other having yi = − 1 with the 
maximum-margin (h).
 The hyper-plane represent by equation wTx-b=0, w is normal vector of the hyper-plane, b/||w|| 
determines the offset of the hyper-plane from the origin along the w.
+
+
+
+ +
+
+
-
-
-
-
-
-
-
-
𝑏
𝑊
ℎ


ISLab- Intelligent Systems Laboratory
Linear classifier
•
We have 
ቐ𝑤𝑇𝑥𝑖−𝑏> 0
𝑤𝑖𝑡ℎ𝑦𝑖= 1
𝑤𝑇𝑥𝑖−𝑏< 0
𝑤𝑖𝑡ℎ𝑦𝑖= −1
⇒𝑦𝑖(𝑤𝑇𝑥𝑖−𝑏) > 0,
𝑖= 1. . 𝑁
•
Distance d((w, b), xi):
 ℎ𝑖= 𝑦𝑖
𝑤𝑇𝑥𝑖−𝑏
𝑤
,
𝑖= 1. . 𝑁
 min
𝑖=1..𝑁ℎ𝑖= min
𝑖=1..𝑁𝑦𝑖
𝑤𝑇𝑥𝑖−𝑏
𝑤
Original objective is equivalent
 h =max
w,𝑏ℎ
(1)
s.t. 𝑦𝑖(𝑤𝑇𝑥𝑖−𝑏) ≥ℎw ,
∀𝑖= 1. . 𝑁
+
+
+
+ +
+
+
-
-
-
-
-
-
-
-
𝑏
𝑊
ℎ


ISLab- Intelligent Systems Laboratory
Linear classifier
• Normalization (w, b) with w
= 1
ℎ
  

min
𝑤,𝑏𝑤
(2)
𝑠. 𝑡.
𝑦𝑖(𝑤𝑇𝑥𝑖−𝑏) ≥1,
∀𝑖= 1. . 𝑛
 Quadratic problem
min
𝑤,𝑏
1
2 𝑤2
(3)
𝑠. 𝑡.
𝑦𝑖(𝑤𝑇𝑥𝑖−𝑏) ≥1,
∀𝑖= 1. . 𝑛
max
w,𝑏 ℎ
(1)
𝑠. 𝑡.
𝑦𝑖(𝑤𝑇𝑥𝑖−𝑏)
≥ℎw ,
∀𝑖= 1. . 𝑛


ISLab- Intelligent Systems Laboratory
Linear classifier
We see that the Lagrange function of (3) is
To calculate L(), 
𝐿(𝜆) ≜inf
𝑤,𝑏𝐿(𝑤, 𝑏, 𝜆)
(5)
𝐿(𝑤, 𝑏, 𝜆) =
1
2 𝑤2 −෍
𝑖=1
𝑁
𝜆𝑖𝑦𝑖(𝑤𝑇𝑥𝑖−𝑏) −1
(4)
𝑠. 𝑡.
𝜆𝑖≥0
𝜕𝐿(𝑤, 𝑏, 𝜆)
𝜕𝑤
= 𝑤−෍
𝑖=1
𝑛
𝜆𝑖𝑦𝑖𝑥𝑖= 0
𝜕𝐿(𝑤, 𝑏, 𝜆)
𝜕𝑏
= ෍
𝑖=1
𝑛
𝜆𝑖𝑦𝑖= 0
⇔
𝑤= ෍
𝑖=1
𝑛
𝜆𝑖𝑦𝑖𝑥𝑖
෍
𝑖=1
𝑛
𝜆𝑖𝑦𝑖= 0
𝐿(𝜆) = 1
2 ෍
𝑖=1
𝑛
𝜆𝑖𝑦𝑖𝑥𝑖
−෍
𝑖=1
𝑛
𝜆𝑖𝑦𝑖෍
𝑗=1
𝑛
𝜆𝑗𝑦𝑗𝑥𝑖
𝑇𝑥𝑗+ ෍
𝑖=1
𝑛
𝜆𝑖
= 1
2 ෍
𝑖=1
𝑛
෍
𝑗=1
𝑛
𝜆𝑖𝜆𝑗𝑦𝑖𝑦𝑗𝑥𝑖
𝑇𝑥𝑗−෍
𝑖=1
𝑛
෍
𝑗=1
𝑛
𝜆𝑖𝜆𝑗𝑦𝑖𝑦𝑗𝑥𝑖
𝑇𝑥𝑗+ ෍
𝑖=1
𝑛
𝜆𝑖= ෍
𝑖=1
𝑛
𝜆𝑖−1
2 ෍
𝑖=1
𝑛
෍
𝑗=1
𝑛
𝜆𝑖𝜆𝑗𝑦𝑖𝑦𝑗𝑥𝑖
𝑇𝑥𝑗
=>


ISLab- Intelligent Systems Laboratory
Linear classifier
• The Lagrange dual problem of
is
𝑚ax
𝜆
෍
𝑖=1
𝑛
𝜆𝑖−1
2 ෍
𝑖=1
𝑛
෍
𝑗=1
𝑛
𝜆𝑖𝜆𝑗𝑦𝑖𝑦𝑗𝑥𝑖
𝑇𝑥𝑗
(5)
𝑠. 𝑡.
𝜆≥0
෍
𝑖=1
𝑛
𝜆𝑖𝑦𝑖= 0
min
𝑤,𝑏
1
2 𝑤2
(3)
𝑠. 𝑡.
𝑦𝑖(𝑤𝑇𝑥𝑖−𝑏) ≥1,
∀𝑖= 1. . 𝑛


ISLab- Intelligent Systems Laboratory
Linear classifier
•
Karush-Kuhn-Tucker (KTT) conditional
=> 1)  If i =0   xi not attend to find (w, b)
      2) If i <> 0  yi(wTxi-b)=1
 𝑏= ቐw𝑇𝑥𝑖−1
w𝑖𝑡ℎ
𝑦𝑖= 1
w𝑇𝑥𝑖+ 1
w𝑖𝑡ℎ
𝑦𝑖= −1
                    xi is support vector
𝜆𝑖[𝑦𝑖(𝑤𝑇𝑥𝑖−𝑏) −1] = 0,
∀𝑖= 1. . 𝑛
+
+
+
+ +
+
+
-
-
-
-
-
-
-
-
Support 
vectors


ISLab- Intelligent Systems Laboratory
Linear classifier with soft margin
• If the data set cannot linear separable we can use “soft margin”
Adds some constrains 
Where i is a slack variables of example xi, C is a trade-off parameter.
min
𝑤,𝑏
1
2 𝑤2
(3)
𝑠. 𝑡.
𝑦𝑖(𝑤𝑇𝑥𝑖−𝑏) ≥1,
∀𝑖= 1. . 𝑛
min
𝑤,𝑏,𝜉
1
2 𝑤2 + 𝐶෍
𝑖=1
𝑛
𝜉𝑖
𝑠. 𝑡.
൝𝑦𝑖(𝑤𝑇𝑥𝑖−𝑏) ≥1 −𝜉𝑖,
𝜉𝑖≥0
∀𝑖= 1. . 𝑛
+
+
+
+
+
+
+
-
-
-
-
-
-
-
-
+
+
-
-
-
-
-
-
+
-
+
+
-
i


ISLab- Intelligent Systems Laboratory
Linear classifier with soft margin
• Similarly, we have Lagrange dual problem 
𝑚ax
𝜆
෍
𝑖=1
𝑛
𝜆𝑖−1
2 ෍
𝑖=1
𝑛
෍
𝑗=1
𝑛
𝜆𝑖𝜆𝑗𝑦𝑖𝑦𝑗𝑥𝑖
𝑇𝑥𝑗
𝑠. 𝑡.
0 ≤𝜆𝑖≤𝐶,
𝑖= 1. . . 𝑛
෍
𝑖=1
𝑛
𝜆𝑖𝑦𝑖= 0


ISLab- Intelligent Systems Laboratory
Outline
Introduction 
1
Support Vector Machine
2
Deep Neural Network
4
Neural Network
3


ISLab- Intelligent Systems Laboratory
Neural Network
An artificial neural network consists of a pool of simple processing 
units which communicate by sending signals to each other over a 
large number of weighted connections.


ISLab- Intelligent Systems Laboratory
Neural Network
A set of major aspects of a parallel distributed model include
▪A set of processing units (cells).
▪A state of activation for every unit, which equivalent to the output of the unit.
▪Connections between the units. Generally each connection is defined by a weight.
▪A propagation rule, which determines the effective input of a unit from its external inputs.
▪An activation function, which determines the new level of activation based on the effective 
input and the current activation.
▪An external input for each unit.
▪A method for information gathering (the learning rule).
▪An environment within which the system must operate, providing input signals and _ if 
necessary _ error signals.


ISLab- Intelligent Systems Laboratory
Output
x1
x2
xm
∑
y
Processing
Input
∑= X1+X2 + ….+Xm =y
. . . . . . . . . 
Neural Network
• How do ANNs work?


ISLab- Intelligent Systems Laboratory
Output
x1
x2
xm
∑
y
Processing
Input
∑= X1w1+X2w2 + ….+Xmwm =y
w1
w2
wm
weights
. . . . . . . . . 
. . . 
. . . 
. . 
Neural Network
• Not all inputs are equal


ISLab- Intelligent Systems Laboratory
Transfer Function 
(Activation Function)
Output
x1
x2
xm
∑
y
Processing
Input
w1
w2
wm
weights
. . . . . . . . . 
. . . 
f(vk)
. . . 
. . 
Neural Network
• The signal is not passed down to the next neuron verbatim


ISLab- Intelligent Systems Laboratory
Neural Network
• Activation function
– Bipolar binary and unipolar binary are called as hard limiting activation functions 
used in discrete neuron model
– Unipolar continuous and bipolar continuous are called soft limiting activation 
functions are  called sigmoidal characteristics. 
Bipolar continuous: 𝑓𝑛𝑒𝑡≜
2
1+exp −𝜆𝑛𝑒𝑡−1
Bipolar binary functions:  𝑓𝑛𝑒𝑡≜𝑠𝑔𝑛𝑛𝑒𝑡= ቊ+1, 𝑛𝑒𝑡> 0
−1, 𝑛𝑒𝑡< 0
Unipolar continuous: 𝑓𝑛𝑒𝑡≜
1
1+exp −𝜆𝑛𝑒𝑡
Unipolar binary functions:  𝑓𝑛𝑒𝑡≜𝑠𝑔𝑛𝑛𝑒𝑡= ቊ1, 𝑛𝑒𝑡> 0
0, 𝑛𝑒𝑡< 0


ISLab- Intelligent Systems Laboratory
Neural Network
• Example


ISLab- Intelligent Systems Laboratory
Neural Network
• Example


ISLab- Intelligent Systems Laboratory
Neural Network
• The output is a function of the input, that is affected by the weights, and 
the transfer functions


ISLab- Intelligent Systems Laboratory
Neural Network
• Example


ISLab- Intelligent Systems Laboratory
Neural Network
• Learning: It’s a process by which a NN adapts itself to a stimulus by making 
proper parameter adjustments, resulting in the production of desired response
– Two kinds of learning
• Parameter learning:- connection weights are updated
• Structure Learning:- change in network structure
• Training: The process of modifying the weights in the 
connections between network layers with the objective of 
achieving the expected output is called training a network. 
– This is achieved through
• Supervised learning
• Unsupervised learning
• Reinforcement learning


ISLab- Intelligent Systems Laboratory
Set initial values of the weights randomly.
Input: truth table of the XOR
Do
▪Read input (e.g. 0, and 0)
▪Compute an output (e.g. 0.60543)
▪Compare it to the expected output. (Diff= 0.60543)
▪Modify the weights accordingly.
Loop until a condition is met
▪Condition: certain number of iterations
▪Condition: error threshold
Neural Network
• How it works?


ISLab- Intelligent Systems Laboratory
Initial weights (small random values ∈[‐1,1])
Transfer function (How the inputs and the weights are 
combined to produce output?)
Error estimation
Weights adjusting
Number of neurons
Data representation
Size of training set
Neural Network
• Design issues


ISLab- Intelligent Systems Laboratory
Linear: The output is proportional to the total 
weighted input.
Threshold: The output is set at one of two values, 
depending on whether the total weighted input is 
greater than or less than some threshold value.
Non‐linear: The output varies continuously but not 
linearly as the input changes.
Neural Network
• Transfer Functions


ISLab- Intelligent Systems Laboratory
Neural Network
• Error estimation
– The root mean square error (RMSE) is a frequently-used measure of the 
differences between values predicted by a model or an estimator and the 
values actually observed from the thing being modeled or estimated
• Weights adjusting
After each iteration, weights should be adjusted to 
minimize the error.
 – All possible weights
 – Back propagation


ISLab- Intelligent Systems Laboratory
Back-propagation is an example of supervised learning is used at 
each layer to minimize the error between the layer’s response and 
the actual data
The error at each hidden layer is an average of the evaluated 
error
Hidden layer networks are trained this way
Neural Network
• Back propagation


ISLab- Intelligent Systems Laboratory
N is a neuron.
Nw is one of N’s inputs weights
Nout is N’s output.
Nw = Nw +Δ Nw
Δ Nw = Nout * (1‐ Nout)* NErrorFactor
NErrorFactor = NExpectedOutput – NActualOutput
This works only for the last layer, as we can know the 
actual output, and the expected output.
Neural Network
• Back propagation


ISLab- Intelligent Systems Laboratory
Neural Network
• Number of neurons
– Many neurons:
• Higher accuracy
• Slower
• Risk of over‐fitting
– Memorizing, rather than understanding
– The network will be useless with new problems.
– Few neurons:
•  Lower accuracy
• Inability to learn at all
– Optimal number.


ISLab- Intelligent Systems Laboratory
Neural Network
• Data representation
– Usually input/output data needs pre‐processing
–  Pictures: Pixel intensity
– Text: A pattern
• It’s a process by which a NN adapts itself to a 
stimulus by making proper parameter adjustments, 
resulting in the production of desired response
• Two kinds of learning
– Parameter learning:- connection weights are updated
– Structure Learning:- change in network structure


ISLab- Intelligent Systems Laboratory
Neural Network
• Size of training set
– No one‐fits‐all formula
– Over fitting can occur if a “good” training set is not chosen
– What constitutes a “good” training set?
•  Samples must represent the general population.
• Samples must contain members of each class.
• Samples in each class must contain a wide range of variations or noise effect.
– The size of the training set is related to the number of hidden neurons


ISLab- Intelligent Systems Laboratory
Neural Network
• Basic models of ANN
Basic Models of ANN
Interconnections
Learning rules
Activation function


ISLab- Intelligent Systems Laboratory
Neural Network
• Classification based on interconnections
Interconnections 
Feed forward
Single layer
Multilayer 
Feed Back
Recurrent 
Single layer
Multilayer 
Network architecture is the arrangement of neurons to form layers 
and connection patterns formed within and between layers 


ISLab- Intelligent Systems Laboratory
Outline
Introduction 
1
Support Vector Machine
2
Deep Neural Network
4
Neural Network
3


ISLab- Intelligent Systems Laboratory
Deep Neural Network 
• How is deep? 
• Is it enough?


ISLab- Intelligent Systems Laboratory
Briefly History 
• Revolution of deep learning


ISLab- Intelligent Systems Laboratory
Briefly History 
❑ LeCun et al. 1998
Neural network with specialized connectivity structure


ISLab- Intelligent Systems Laboratory
Briefly History 
❑AlexNet (2012): 
Same model as LeCun’98 but:
- Bigger model (8 layers)
-- GPU implementation (50x speedup over CPU)


ISLab- Intelligent Systems Laboratory
Briefly History 
❑AlexNet (2012): 
Same model as LeCun’98 but:
- Bigger model (8 layers)
-- GPU implementation (50x speedup over CPU)


ISLab- Intelligent Systems Laboratory
Briefly History 
❑AlexNet (2012): 
Same model as LeCun’98 but:
- Bigger model (8 layers)
-- GPU implementation (50x speedup over CPU)


ISLab- Intelligent Systems Laboratory
Briefly History 
❑VGGNet by Karen and Andrew:


ISLab- Intelligent Systems Laboratory
Briefly History 
❑ GoogLeNet:


ISLab- Intelligent Systems Laboratory
Briefly History 
• R-CNN: Region convolution neural network
[1] Girshick, Ross, et al. “Rich feature hierarchies for 
accurate object detection and semantic 
segmentation”, In: Proceedings of the IEEE 
conference on computer vision and pattern 
recognition, pp.580-587, 2014.
[2] Ren, Shaoqing, et al. “Faster R-CNN: Towards 
real-time object detection with region proposal 
networks”, In: Advances in neural information 
processing systems, p.91-99, 2015.


ISLab- Intelligent Systems Laboratory
Briefly History 
• Vinyals, Oriol, et al. “Show and tell: A neural image caption generator”, In: Proceedings of the 
IEEE conference on computer vision and pattern recognition, 2015


ISLab- Intelligent Systems Laboratory
Briefly History 
• GrowNet (2020) 


ISLab- Intelligent Systems Laboratory
Briefly History 
• EfficientNet,2020 


ISLab- Intelligent Systems Laboratory
Deep Neural Network
• Consider learning an image:
– Some patterns are much smaller than the whole image
“beak” detector
Can represent a small region with fewer parameters


ISLab- Intelligent Systems Laboratory
Deep Neural Network
• Same pattern appears in different places:
They can be compressed!
What about training a lot of such “small” detectors
and each detector must “move around”.
“upper-left beak”
detector
“middle beak”
detector
They can be 
compressed
 to the same parameters.


ISLab- Intelligent Systems Laboratory
Deep Neural Network 
• Deep Convolutional Neural Network 


ISLab- Intelligent Systems Laboratory
Deep Neural Network 
• Deep Convolutional Neural Network 
FIGURE: A CNN containing all the basic elements of a LeNet architecture. 
Points A and B are specific values to be addressed later in this section. The last pooled 
feature maps are vectorized and serve as the input to a fully connected neural network. 
The class to which the input image belongs is determined by the output neuron with the 
highest value


ISLab- Intelligent Systems Laboratory
Deep CNN
• A convolutional layer
– A CNN is a neural network with some convolutional layers 
– (and some other layers).  A convolutional layer has a number 
– of filters that does convolutional operation. 
A filter
Beak detector
FIGURE:
Top row: How 
the sizes of 
receptive fields 
and pooling 
neighborhoods
affect the sizes 
of feature maps 
and pooled 
feature maps.
Bottom row: An 
image example


ISLab- Intelligent Systems Laboratory
Deep CNN
6 x 6 image
1
-1
-1
-1
1
-1
-1
-1
1
Filter 1
-1
1
-1
-1
1
-1
-1
1
-1
Filter 2
…
…
These are the network 
parameters to be learned.
Each filter detects a 
small pattern (3 x 3). 
• Convolution
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0


ISLab- Intelligent Systems Laboratory
Deep CNN
• Convolution
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
6 x 6 image
1
-1
-1
-1
1
-1
-1
-1
1
Filter 1
3
-1
-1
stride=1
Dot 
product


ISLab- Intelligent Systems Laboratory
Deep CNN
• Convolution
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
6 x 6 image
1
-1
-1
-1
1
-1
-1
-1
1
Filter 1
3
-3
-3
If stride=2


ISLab- Intelligent Systems Laboratory
Deep CNN
• Convolution
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
6 x 6 image
1
-1
-1
-1
1
-1
-1
-1
1
Filter 1
3
-1
-1
-3
-3
-1
-1
-3
-3
1
0
-3
-3
-3
-3
-3
-3
0
1
3
-2
-2
-2
-2
-1
-1
stride=1


ISLab- Intelligent Systems Laboratory
Deep CNN
• Convolution
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
6 x 6 image
3
-1
-1
-3
-3
-1
-1
-3
-3
1
0
-3
-3
-3
-3
-3
-3
0
1
3
-2
-2
-2
-2
-1
-1
-1
1
-1
-1
1
-1
-1
1
-1
Filter 2
-1
-1
-1
-1
-1
-1
-1
-1
-1
-1
-1
-1
-2
-2
1
-1
-1
-1
-1
-2
-2
1
-1
-1
0
-4
-4
3
Repeat this for each filter
stride=1
Two 4 x 4 images
Forming 2 x 4 x 4 matrix
Feature
Map


ISLab- Intelligent Systems Laboratory
Deep CNN
• Color image: RGB 3 channels
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
1
-1
-1
-1
1
-1
-1
-1
1
Filter 1
-1
1
-1
-1
1
-1
-1
1
-1
Filter 2
1
-1
-1
-1
1
-1
-1
-1
1
1
-1
-1
-1
1
-1
-1
-1
1
-1
1
-1
-1
1
-1
-1
1
-1
-1
1
-1
-1
1
-1
-1
1
-1
Color image
Convolution


ISLab- Intelligent Systems Laboratory
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
image
convolution
-1
1
-1
-1
1
-1
-1
1
-1
1
-1
-1
-1
1
-1
-1
-1
1
1
x
2
x
…
…
36
x
…
…
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
Fully-
connected
Deep CNN
• Convolution v.s. Fully Connected
Convolution


ISLab- Intelligent Systems Laboratory
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
6 x 6 image
1
-1
-1
-1
1
-1
-1
-1
1
Filter 1
1
2
3
…
8
9
…
13
14
15
…
Only 
connect to 9 
inputs, not 
fully 
connected
Only 
connect to 9 
inputs, not 
fully 
connected
4:
10:
16
1
0
0
0
0
1
0
0
0
0
1
1
3
fewer parameters!
Deep CNN
Convolution


ISLab- Intelligent Systems Laboratory
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
1
-1 -1
-1
1
-1
-1 -1
1
Filter 1
1:
2:
3:
…
7:
8:
9:
…
13:
14:
15:
…
4:
10:
16:
1
0
0
0
0
1
0
0
0
0
1
1
3
-1
-1
Shared 
weights
Shared 
weights
6 x 6 image
Fewer parameters
Even fewer parameters
Deep CNN
• a
Convolution


ISLab- Intelligent Systems Laboratory
Deep CNN
• The whole CNN
Fully Connected 
Feedforward network
cat dog ……
Convolution
Max Pooling
Convolution
Max Pooling
Flattened
Can 
repeat 
many 
times


ISLab- Intelligent Systems Laboratory
Deep CNN
Why Pooling?
➢ Subsampling pixels will not change the object
Subsampling
bird
bird
We can subsample the pixels to make image smaller 
=> fewer parameters to characterize the image
• A CNN compresses a fully connected network in two ways:
– Reducing number of connections
– Shared weights on the edges
– Max pooling further reduces the complexity


ISLab- Intelligent Systems Laboratory
Deep CNN
• Max Pooling
3
-1
-1
-3
-3
-1
-1
-3
-3
1
0
-3
-3
-3
-3
-3
-3
0
1
3
-2
-2
-2
-2
-1
-1
-1
1
-1
-1
1
-1
-1
1
-1
Filter 2
-1
-1
-1
-1
-1
-1
-1
-1
-1
-1
-1
-1
-2
-2
1
-1
-1
-1
-1
-2
-2
1
-1
-1
0
-4
-4
3
1
-1
-1
-1
1
-1
-1
-1
1
Filter 1


ISLab- Intelligent Systems Laboratory
Deep CNN
• Max Pooling


ISLab- Intelligent Systems Laboratory
Deep CNN
• Max Pooling
1
0
0
0
0
1
0
1
0
0
1
0
0
0
1
1
0
0
1
0
0
0
1
0
0
1
0
0
1
0
0
0
1
0
1
0
6 x 6 image
3
0
1
3
-1
-1
1
3
0
2 x 2 image
Each filter 
is a channel
New image 
but smaller
Conv
Max
Pooling


ISLab- Intelligent Systems Laboratory
Deep CNN
• The whole CNN
Convolution
Max Pooling
Convolution
Max Pooling
Can 
repeat 
many 
times
A new image
The number of channels is the 
number of filters
Smaller than the original image
3
0
1
3
-1
-1
1
3
0


ISLab- Intelligent Systems Laboratory
Deep CNN
• The whole CNN
Fully Connected 
Feedforward network
cat dog ……
Convolution
Max Pooling
Convolution
Max Pooling
Flattened
A new image
A new image


ISLab- Intelligent Systems Laboratory
Deep CNN
• Flattening
3
0
1
3
-1
1
3
0
Flattened
3
0
1
3
-1
1
0
3
Fully Connected 
Feedforward network


ISLab- Intelligent Systems Laboratory
Only modified the network structure and input 
format (vector -> 3-D tensor)
Convolution
Max Pooling
Convolution
Max Pooling
input
1
-1
-1
-1
1
-1
-1
-1
1
-1
1
-1
-1
1
-1
-1
1
-1
There are 
25 3x3 
filters.
…
…
Input_shape = ( 28 , 28 , 1)
1: black/white, 3: RGB
28 x 28 pixels
3
-1
-1
-3
-3
1
3
Deep CNN
• CNN in Keras


ISLab- Intelligent Systems Laboratory
Only modified the network structure and input 
format (vector -> 3-D array)
Convolution
Max Pooling
Convolution
Max Pooling
Input
1 x 28 x 28
1 x 28 x 28
25 x 26 x 26
25 x 26 x 26
25 x 13 x 13
25 x 13 x 13
50 x 11 x 11
50 x 11 x 11
50 x 5 x 5
50 x 5 x 5
How many parameters for each filter?
How many parameters for each filter?
9
225=
25x9
Deep CNN
• CNN in Keras


ISLab- Intelligent Systems Laboratory
Only modified the network structure and input 
format (vector -> 3-D array)
Convolution
Max Pooling
Convolution
Max Pooling
Input
1 x 28 x 28
1 x 28 x 28
25 x 26 x 26
25 x 26 x 26
25 x 13 x 13
25 x 13 x 13
50 x 11 x 11
50 x 11 x 11
50 x 5 x 5
50 x 5 x 5
Flattened
1250
1250
Fully connected 
feedforward network
Output
Deep CNN
• CNN in Keras


ISLab- Intelligent Systems Laboratory
Deep CNN
Example: Details analysis of CNN architechture
Basic parameters
• I grayscale image, size 28×28
• k¹ is kernel, size 3D array 6×5×5
• b¹ is bias, size vector 6
• k² is 12 kernels, size 3D array 6×5×5
• b² is bias, size vector 12
• w is weight, size 2D array 10×192
• b is bias, size vector 10
• O is output, size vector 10


ISLab- Intelligent Systems Laboratory
Deep CNN
• Details of architecture (C1 and P1)
Assum that convolution with stride is set =1


ISLab- Intelligent Systems Laboratory
Deep CNN
Example:
• Details of architecture (C1 and P1)


ISLab- Intelligent Systems Laboratory
Deep CNN
Example:
• Details of architecture (C2, P2, FC)


ISLab- Intelligent Systems Laboratory
Deep CNN
Example:


ISLab- Intelligent Systems Laboratory
Deep CNN
Example:
16 element x 12=192


ISLab- Intelligent Systems Laboratory
Deep CNN
• Example
import cv2 
import numpy as np 
import matplotlib.pyplot as plt 
import tensorflow as tf
from tensorflow.keras import datasets, layers, models
import matplotlib.pyplot as plt
model =models.Sequential()
model.add(layers.Conv2D(32, (3, 3), input_shape=(32, 32, 3)))
model.add(layers.MaxPooling2D((2, 2)))
model.add(layers.Conv2D(64, (3, 3), activation='relu'))
model.add(layers.MaxPooling2D((2, 2)))
model.add(layers.Conv2D(64, (3, 3), activation='relu'))
model.add(layers.Flatten())
model.add(layers.Dense(64, activation='relu'))
model.add(layers.Dense(10))
#Load data
(train_im, train_l), (test_im, test_l) = datasets.cifar10.load_data()
train_im, test_i = train_im / 255.0, test_im / 255.0
model.compile(optimizer='adam', 
loss=tf.keras.losses.SparseCategoricalCrossentropy 
(from_logits=True),metrics=['accuracy’])
#Training
history = model.fit(train_im, train_l, epochs=30,       
validation_data=(test_im, test_l))
#Evaluation
test_loss, test_acc = model.evaluate(test_im,  test_l)
print(test_acc)
pip install tensorflow


ISLab- Intelligent Systems Laboratory
Deep CNN
• CNN Architecture 
64x64x3
Dataset GTSRB
dataset 70% for training 
and 30% for testing
https://colab.research.google.com


ISLab- Intelligent Systems Laboratory
Deep CNN
• training progress


ISLab- Intelligent Systems Laboratory
Deep CNN
• Exercise: Creating a CNN structure as follow




Thanks for your attention!
Q&A


