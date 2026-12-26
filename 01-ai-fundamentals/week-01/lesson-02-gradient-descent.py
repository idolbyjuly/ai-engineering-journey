#Training data
sizes = [1, 2, 3]
actual_prices = [100, 200, 300]

#Initializing model parameters
weight = 0.0

#Learning rate
learning_rate = 0.01

#Training
for epoch in range(100):
    predictions = [weight * size for size in sizes]

    #Calculating the loss (Mean Squared Error)
    errors = [
        predictions[i] - actual_prices[i]
        for i in range(len(sizes))
    ]

    loss = sum(error ** 2 for error in errors) / len(errors)

    #Calculating the gradient of MSE with respect to the weight
    gradient = sum(2 * errors[i] * sizes[i] for i in range(len(sizes))) / len(sizes)

    #Updating the weight using gradient descent
    weight -= learning_rate * gradient

    if epoch % 10 == 0:
        print(f"Epoch {epoch}: Loss = {loss}, Weight = {weight}")

print(f"Final weight after training: {weight}")
print(f"Predicted prices for size 4: {weight * 4}")