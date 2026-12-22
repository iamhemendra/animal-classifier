# Animal Image Classifier

## About

Animal Image Classifier is an image-classification app for recognizing animals in uploaded photos. It uses an EfficientNetB0 architecture with transfer learning to predict across 90 supported animal classes. The repository includes the trained Keras model and its class labels, so you can run predictions without training the model yourself.

Upload an image through the Gradio interface to see the three highest-scoring class predictions. Before inference, the app corrects the image's EXIF orientation, converts it to RGB, and resizes it to 224x224 pixels. The project reports **92.84% test accuracy**; the confusion matrix is shown below.

## Features

- Predicts among 90 animal classes and displays the top three predictions.
- Corrects image orientation, converts to RGB, and resizes images to 224x224 before inference.
- Runs through a local Gradio web interface.
- Includes the model, class labels, and evaluation confusion matrix.

## Results

The project reports **92.84% test accuracy**.

![Confusion matrix for the animal classifier](assets/confusion_matrix.png)

## Setup

Use Python with `pip`. From the project root, install the project dependencies:

```shell
python -m pip install -r requirements.txt
```

## Run

From the project root, start the app:

```shell
python app.py
```

Open the local URL printed by Gradio, upload an animal image, and view the top-three class predictions and scores.

## Model and classes

The included `model/animal_classifier.keras` is the classifier model. `model/classes.json` contains the 90 output labels in the order used by the app. The project describes the model as EfficientNetB0 transfer learning; dataset provenance and training details are not documented in the available project files.

<details>
<summary>View all 90 classes</summary>

antelope, badger, bat, bear, bee, beetle, bison, boar, butterfly, cat, caterpillar, chimpanzee, cockroach, cow, coyote, crab, crow, deer, dog, dolphin, donkey, dragonfly, duck, eagle, elephant, flamingo, fly, fox, goat, goldfish, goose, gorilla, grasshopper, hamster, hare, hedgehog, hippopotamus, hornbill, horse, hummingbird, hyena, jellyfish, kangaroo, koala, ladybugs, leopard, lion, lizard, lobster, mosquito, moth, mouse, octopus, okapi, orangutan, otter, owl, ox, oyster, panda, parrot, pelecaniformes, penguin, pig, pigeon, porcupine, possum, raccoon, rat, reindeer, rhinoceros, sandpiper, seahorse, seal, shark, sheep, snake, sparrow, squid, squirrel, starfish, swan, tiger, turkey, turtle, whale, wolf, wombat, woodpecker, zebra

</details>

## Project structure

```text
.
├── .gitignore
├── app.py
├── assets/
│   └── confusion_matrix.png
├── model/
│   ├── animal_classifier.keras
│   └── classes.json
├── requirements.txt
└── README.md
```
