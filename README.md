# Stocky

Stocky is a handwritten (**handtyped**) neural network that uses linear regression on past stock data gathered from AlphaVantage API to predict future stock data.

Currently it predicts for only one parameter that is closing price, and for that it has only a single neuron (**literally a single brain cell**).

## Contents of the readme

**1. How to setup on your system**
  - Getting your own API
  - Setting it up in the cloned repository

**2. How to use**
  - Viewing predictions
  - Analysing evaluation
  - Usage guidelines

**3. The math involved**
  - The boring part

### 1. How to setup on your system
  #### Getting your own API

  Step 1: Get your own free API from https://www.alphavantage.co/ and copy it somewhere safe.
  
  #### Setting it up in the cloned repository
  Step 2: Clone the official stocky repository https://github.com/Ryan-code-pro/Stocky.git
    
  Step 3: Now open the repository in your respective editor
    
  Step 4: Open your desired terminal, change directory to the cloned repository

  Step 5: Create a new virtual environment for ex. (in windows) paste in command prompt "python -m venv .stocky"

  Step 6: Actiavte the virtual environment ,for the given example, paste in commnad prompt.stocky\Scripts\activate.bat

  Step 7: Install the given dependencies  
      - numpy
      - matplotlib
      - pandas
      - requests
      - python-dotenv
      - PySide6

  Step 8: Now run ui.py

  Step 9: When it asks for your api paste your copied api key (note: your api key will not be visible after being pasted the prompt will still be blank, just hit enter)

  Step 10: You will now be able to see the ui.

### 2. How to use
  #### Viewing predictions
  Navigate to dashboard in the ui,
  Notice that there are two graphs, one a straight line the other quite zig zag.
  The zig zag graph is the actual past data the model has just trained on, straight line represents our prediction model,
  The points that the straight line touches next after the past data ends are our future predictions

  Now navigate to predictions, here you will see all the future predictions made by themodel till a certain date, orgainised and sorted with respect to date.

  #### Analysing evaluation
  Navigate to analyse on the ui,
  You will see a table that says "actual up" "predicted up" "actual down" "predicted down"
  They tell us:
  True Negative(TN) : how many no. of times has it happened that the model has predicted a downfall in the stock and it actually happened

  True Positive(TN) : how many no. of times has it predicted an upward growth and it actually happened
      
  False Negative(FN) : how many no. of times has it predicted a downfall but actually the stock went up
      
  False Positive(FN) : how many no. of times has it predicted an upward growth but actually the stock fell down

  These help us calculate the accuracy, specificity, precision, recall, and lastly F1 score

  #### Usage guidelines
  This model is made solely for demonstration purposes only, DO NOT TRUST IT WITH MONEY!!!!!

### 3. The math involved

I'll try to explain this in the most humanly understandable way( beware this part can be scary)

**Data  Preparation**

The first thing that we do before building any kind of AI model is prepare data. The stock data gathered from API is sorted into a dataframe using pandas, then each trading day is assigned a numerical index *x*, and it's closing price is represented by *y*. The dataset is split into 80% training data and 20% testing data. Before starting the training process we calculate a few statistical values to understand price movements.

**Data processing**

We measure the percentage change in closing price i.e. **Daily percentage return** by,

<img width="391" height="92" alt="image" src="https://github.com/user-attachments/assets/831dcb2e-2824-4c37-bb6e-871d44086c97" />

Then we calculate the average closing price over a selected period, i.e. Moving Average,

<img width="250" height="80" alt="image" src="https://github.com/user-attachments/assets/02360198-7e4a-441c-ae4d-6d9df154b8dc" />







