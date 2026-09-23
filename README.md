# Traffic Sign Classification

## Project Overview

This project implements a convolutional neural network (CNN) using TensorFlow/Keras to classify German traffic signs from the GTSRB (German Traffic Sign Recognition Benchmark) dataset. The dataset contains 43 categories of traffic signs with thousands of labeled images.

## Implementation

### load_data()

The `load_data` function reads images from the GTSRB dataset directory structure. Each subdirectory (0-42) represents a traffic sign category. Images are read using OpenCV (`cv2.imread`) and resized to 30x30x3 pixels to match the input shape expected by the neural network. The function returns a tuple of image arrays and corresponding integer labels.

### get_model()

The neural network architecture consists of:
- **Conv2D layer**: 32 filters, 3x3 kernel, ReLU activation, input shape (30, 30, 3)
- **MaxPooling2D**: 2x2 pool size
- **Conv2D layer**: 64 filters, 3x3 kernel, ReLU activation
- **MaxPooling2D**: 2x2 pool size
- **Conv2D layer**: 64 filters, 3x3 kernel, ReLU activation
- **Flatten**: Converts 2D feature maps to 1D
- **Dense layer**: 64 units, ReLU activation
- **Output layer**: 43 units (one per traffic sign category), softmax activation

The model uses the **Adam optimizer** and **categorical crossentropy loss**, with **accuracy** as the evaluation metric.

## Experimentation Process

Initially, I experimented with simpler architectures — a single Conv2D layer followed by a Dense layer — but this resulted in poor accuracy (~60%). Adding a second Conv2D layer improved accuracy significantly (~85%).

I also tested different filter sizes and numbers of convolutional layers. A three-layer CNN with increasing filter counts (32 → 64 → 64) achieved the best results. Using fewer filters or skipping pooling layers led to overfitting. Adding dropout layers did not significantly improve performance for this dataset size.

The final model achieves approximately **93-95% test accuracy** after 10 epochs of training.

## How to Run

```bash
# Install dependencies
pip3 install -r requirements.txt

# Train and evaluate the model
python traffic.py gtsrb model.h5
```

## Results

- Training accuracy: ~98%
- Test accuracy: ~93-95%
- Training time: ~2 minutes (10 epochs on CPU)
