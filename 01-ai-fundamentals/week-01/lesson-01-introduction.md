# Lesson 01 — Introduction to Machine Learning

> **Week 01:** AI & Machine Learning Fundamentals

![Status](https://img.shields.io/badge/status-completed-green)
![Topic](https://img.shields.io/badge/topic-machine%20learning-blue)

## 1. Introduction

**Machine Learning (ML)** is one of the fundamental technologies behind modern Artificial Intelligence.

Unlike traditional programming, in which developers explicitly define rules for a computer to follow, Machine Learning enables computers to learn patterns from data and use those patterns to make predictions or decisions.

In this lesson, we start from zero and explore:

- How Machine Learning works
- Why it is useful
- How data is used to train a model
- How trained models produce predictions

The goal is to develop a clear mental model before moving into mathematical foundations and practical implementation.

## 2. Learning Objectives

By the end of this lesson, I should be able to:

- [x] Explain what Machine Learning is
- [x] Distinguish traditional programming from Machine Learning
- [x] Understand the three main types of Machine Learning
- [x] Differentiate regression and classification
- [x] Understand datasets, features, labels, and models
- [x] Explain the difference between training and inference
- [x] Describe a basic Machine Learning workflow

## 3. Topics Covered

### 3.1 What Is Machine Learning?

Machine Learning is a branch of Artificial Intelligence that allows computers to learn patterns from data without being explicitly programmed with every possible rule.

Instead of manually defining every condition, developers provide:

1. Input data
2. A learning algorithm
3. Example results or feedback
4. A model that learns from the examples

### 3.2 Traditional Programming vs. Machine Learning

#### Traditional Programming

```text
Input + Rules → Output
```

Developers write explicit instructions and rules to produce an expected result.

#### Machine Learning

```text
Input Data + Expected Results → Learning Algorithm → Model
```

The model learns patterns from examples and uses those patterns to make predictions on new data.

### 3.3 Three Main Types of Machine Learning

| Type | Description | Example |
|---|---|---|
| Supervised Learning | Learns from labeled data | House price prediction |
| Unsupervised Learning | Finds patterns in unlabeled data | Customer segmentation |
| Reinforcement Learning | Learns through actions and feedback | Game-playing AI |

### 3.4 Regression vs. Classification

#### Regression

Regression predicts a continuous numerical value.

**Examples:**

- Predicting house prices
- Forecasting temperature
- Estimating delivery time

#### Classification

Classification predicts a category or class.

**Examples:**

- Spam or not spam
- Fraudulent or legitimate transaction
- Positive or negative review

### 3.5 Core Machine Learning Terminology

| Term | Definition |
|---|---|
| Dataset | A collection of data used for Machine Learning |
| Feature | An input variable used by a model |
| Label | The target value the model is learning to predict |
| Model | The learned representation of patterns from data |
| Training | The process of learning patterns from data |
| Inference | Using a trained model to make predictions |

**Important distinction:**

- **Features** = Inputs ($X$)
- **Labels** = Expected outputs ($Y$)

For example, in house price prediction:

| Size (Feature) | Bedrooms (Feature) | Price (Label) |
|---:|---:|---:|
| 80 m² | 2 | $500,000 |
| 100 m² | 3 | $650,000 |
| 120 m² | 3 | $780,000 |

The model learns the relationship between the input features and the target label.

### 3.6 Training vs. Inference

| Stage | Purpose | Example |
|---|---|---|
| Training | The model learns patterns from historical data | Learning from previous house prices |
| Inference | The trained model receives new input and generates a prediction | Predicting the price of a new 110 m² house |

## 4. Real-World Applications

Machine Learning is widely used in:

- Financial fraud detection
- Credit risk assessment
- Recommendation systems
- Email spam detection
- Image recognition
- Customer behavior analysis
- Predictive maintenance

These examples demonstrate how Machine Learning can identify patterns and support decisions in real-world systems.

## 5. Practical Learning Approach

This lesson focuses on understanding concepts rather than implementing code.

The learning process includes:

1. Learning the fundamental concepts
2. Understanding the differences between ML approaches
3. Analyzing real-world examples
4. Practicing identification of features and labels
5. Completing a knowledge assessment
6. Reviewing incorrect answers and reinforcing weak concepts

## 6. Knowledge Assessment

A four-question knowledge check was completed.

| Result | Performance |
|---:|---|
| 3/4 | 75% |

**Key area for reinforcement:**

- Clearly distinguish **features** (input variables) from **labels** (prediction targets).

> The objective is to understand the underlying concepts rather than memorize definitions.

## 7. Scope of This Lesson

This lesson establishes the conceptual foundation for Machine Learning.

The following topics are intentionally reserved for subsequent lessons:

- Loss functions
- Gradient descent
- Learning rate
- Linear regression implementation
- Model training and optimization

These topics will progressively introduce the mathematical and practical engineering aspects of Machine Learning.

## 8. Learning Outcome

After completing Lesson 1, I should be able to explain:

- What Machine Learning is
- Why it differs from traditional rule-based programming
- How supervised, unsupervised, and reinforcement learning work
- The difference between regression and classification
- How features and labels are used in a dataset
- How training and inference fit into a Machine Learning workflow

> **Key takeaway:** Machine Learning is about learning patterns from data.

Understanding the relationship between data, features, labels, and models is the first step toward building AI-powered systems.

---

## ➡️ Next Lesson

**Loss Function — How Does a Machine Learning Model Know Whether Its Prediction Is Wrong?**