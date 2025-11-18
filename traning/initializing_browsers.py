import time


## Initialize the Chrome Browser
from selenium import webdriver
c_driver = webdriver.Chrome()
time.sleep(30)

# The above command will close the browser automatically

#----------------------------------------------------------------------------------
## To prevent the browser from automatically closing, use the below code

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

c_driver = webdriver.Chrome(opts)

##########################################################################################

## Initialize the Firefox browser
from selenium import webdriver
f_driver = webdriver.Firefox()

## Firefox browser will not close automatically.
## So no need to consider FirefoxOptions and add_experimental_option attribute

##########################################################################################

## Initialize the Edge browser
from selenium import webdriver
e_driver = webdriver.Edge()

## The above command will close the browser automatically

#----------------------------------------------------------------------------------
# To prevent the browser from automatically closing, use the below code

from selenium import webdriver

opts = webdriver.EdgeOptions()
opts.add_experimental_option("detach", True)

e_driver = webdriver.Edge(opts)
































