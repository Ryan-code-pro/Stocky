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


