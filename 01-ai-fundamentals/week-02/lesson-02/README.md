# Lesson 2 — Dot Product

## Overview

This lesson introduces Dot Product, a fundamental mathematical operation used in Machine Learning, Neural Networks, and Large Language Models.

Dot Product combines input features and model weights to calculate a weighted sum.

## 1. What Is Dot Product?

Dot Product is the operation of multiplying corresponding elements from two vectors and adding the results together.

**Formula:**

$$
\mathbf{x}\cdot\mathbf{w}=\sum_{i=1}^{n}x_iw_i
$$

**Example:**

```python
import numpy as np
X = np.array([2, 3, 4])
W = np.array([10, 20, 30])
result = np.dot(X, W)
print(result)  # 200
```

**Calculation:**

```text
(2 × 10) + (3 × 20) + (4 × 30)
= 20 + 60 + 120
= 200
```

## 2. Dot Product in Machine Learning

In Linear Regression, a model can calculate a prediction using:

$$
\hat{y}=X\cdot W+b
$$

**Where:**

* X: Input features
* W: Model weights
* b: Bias
* ŷ: Predicted output

**Example:**

```python
import numpy as np
X = np.array([800, 2, 10])
W = np.array([200, 30000, -5000])
b = 20000
result = np.dot(X, W)
prediction = result + b
print("Dot Product:", result)
print("Prediction:", prediction)
```

**Output:**

```text
Dot Product: 170000
Prediction: 190000
```

## 3. Understanding Weights

Weights determine how strongly each input feature contributes to the prediction.

| Feature | Weight | Interpretation |
|---|---:|---|
| Size | +200 | Larger size increases predicted price |
| Bedrooms | +30,000 | More bedrooms increase predicted price |
| Age | -5,000 | Older properties decrease predicted price |

During model training, weights are adjusted to minimize prediction error.

This connects Dot Product to Loss Functions and Gradient Descent from Week 1.

## 4. Important Rules

Two vectors must have the same number of elements to calculate their Dot Product.

**Valid:**

```python
np.dot([1, 2, 3], [4, 5, 6])
```

**Invalid:**

```python
np.dot([1, 2, 3], [4, 5])
```

## 5. NumPy Operations

Two common ways to calculate Dot Product:

```python
np.dot(X, W)
X @ W
```

For two one-dimensional vectors, both calculate the Dot Product.

## 6. Dot Product in Neural Networks

A basic neuron performs a weighted sum of its inputs:

$$
z=x_1w_1+x_2w_2+\cdots+x_nw_n+b
$$

The result is then passed through an activation function:

$$
output=f(z)
$$

Dot Product is therefore one of the fundamental calculations inside a Neural Network.

## 7. Key Takeaways

* Dot Product multiplies corresponding vector elements and sums the results.
* Input features and model weights are combined through Dot Product.
* Weights determine each feature’s contribution.
* Bias adds an offset to the prediction.
* Dot Product is a fundamental operation in Neural Networks and modern AI models.

## 8. Practice Assignment

* [ ] Create two NumPy vectors.
* [ ] Calculate Dot Product using np.dot().
* [ ] Calculate it again using @.
* [ ] Implement a simple house price prediction formula.
* [ ] Change a model weight and observe how the prediction changes.

## Next Lesson

Lesson 3 — Matrix Operations

**Topics:**

* Matrix Multiplication
* Matrix Transpose
* Matrix Shapes and Dimensions
* Batch Prediction
* NumPy Matrix Operations