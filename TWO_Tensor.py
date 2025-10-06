
import torch

# Create a PyTorch constant tensor
tensor = torch.tensor(5.0)

# Create two tensors
tensor1 = torch.tensor([[1, 2], [3, 4]])
tensor2 = torch.tensor([[5, 6], [7, 8]])

# Perform element-wise multiplication
result = torch.mul(tensor1, tensor2)

# Print the result
print(result)