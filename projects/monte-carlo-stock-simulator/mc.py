"""
Monte carlo method is a computational sim on repeated random sampling, 
random variables and their distribution
non normal, multivariate probabilities, 
increasing sims, and samples, we converge on exact solution
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import datetime as dt
import yfinance as yf # get yahoo specific data

# import data
def get_data(stocks, start, end): 
    
    stockData = yf.download(stocks, start=start, end=end)["Close"] # get data back and get our close prices
    returns = stockData.pct_change().dropna() # calculate daily percentage returns and remove missing values
    
    meanReturns = returns.mean() # average daily return for each stock
    covMatrix = returns.cov() # measure how stocks move relative to one another
    
    return meanReturns, covMatrix

# define our stocks and timeframe
stockList = ["RY", "SHOP", "ENB", "CNR", "AEM", "ATD"] # selected TSX-listed companies
stocks = [stock + ".TO" for stock in stockList] # add TSX identifier for Yahoo Finance
endDate = dt.datetime.now()
startDate = endDate - dt.timedelta(days=300) # use the past 300 days of data

meanReturns, covMatrix = get_data(stocks, startDate, endDate)


# have data, define weights for portfolio
weights = np.random.random(len(meanReturns)) # assign random weights to each stock
weights /= np.sum(weights) # normalize weights so they add up to 100%

# monte carlo Method
mc_sims = 10000 # number of different market scenarios to simulate
T = 252 # timeframe in trading days (approximately one trading year)

meanM = np.full(shape=(T,len(weights)), fill_value=meanReturns) # create matrix of expected daily returns
meanM = meanM.T # transpose matrix to match our calculations

portfolio_sims = np.full(shape=(T, mc_sims), fill_value=0.0) # store portfolio value for every simulation

initialPortfolio = 100000 # starting portfolio value

for m in range(0,mc_sims): 
    # MC Loops
    Z = np.random.normal(size=(T, len(weights))) # generate random market shocks for each stock and day
    L = np.linalg.cholesky(covMatrix) # decompose covariance matrix to incorporate stock correlations
    dailyReturns = meanM + np.inner(L,Z) # generate correlated daily returns
    portfolio_sims[:, m] = np.cumprod(np.inner(weights, dailyReturns.T)+1)*initialPortfolio # compound daily returns to calculate portfolio value

# plot all simulated portfolio trajectories
plt.plot(portfolio_sims)
plt.ylabel("Portfolio Value ($)")
plt.xlabel("Days")
plt.title("MC simulation of a portfolio")
plt.show()
