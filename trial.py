import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Initialize the model
model = Sequential()

# Add the layers based on the description
model.add(Dense(64, input_dim=1000, activation='relu'))  # First dense layer (input layer)
model.add(Dense(32, activation='relu'))  # Second dense layer
model.add(Dense(32, activation='relu'))  # Third dense layer
model.add(Dense(5, activation='softmax'))  # Output layer with 5 output units

# Print the model summary
model.summary()