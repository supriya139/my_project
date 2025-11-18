'''
class name  :   If we are having class attribute, then we can go for "class name" locator.

                DRAWBACKS
                *   class name is not unique
                    Incase of multiple occurances, "class name" locator will consider the first occurance
                *   class name cannot locate the spaces
                    If we are having space in the value of the class attribute, then we shoould replace the space with dot.

'''

import time

# ## Eg1
# from selenium import webdriver
#
# driver = webdriver.Firefox()
#
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
# driver.find_element('class name', 'ico-register').click()
# time.sleep(2)
# driver.find_element('class name', 'ico-login').click()
# time.sleep(2)
# driver.find_element('class name', 'ico-cart').click()

# ####################################################################################
#
# ## Eg2
#
# from selenium import webdriver
#
# driver = webdriver.Firefox()
#
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# driver.find_element('class name','from-control').send_keys('sai')
# driver.find_element('class name', 'form-control').send_keys('sai@gmail.com')
#
# ## Both the data will be filled in the same textbox
#  Incase of multiple occurances, "class name" locator will consider the first occurance
#
####################################################################################

# ## Eg3
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
#
# driver.find_element('class name', 'inputtext _58mg _5dba _2ph-').send_keys('Amit')
#
# ## NoSuchElementException
# ## Because, class name locator cannot locate the spaces

##--------------------------------------------------------------------------------------------------

# ## To avoid the error, replace the space with dot(.)

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://www.facebook.com/r.php?entry_point=login')
time.sleep(2)

driver.find_element('class name', 'inputtext._58mg._5dba._2ph-').send_keys('Amit')

#############################################################

# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.instagram.com/')
# time.sleep(2)
# driver.find_element('class name', '_aa4b._add6._ac4d._ap35').send_keys('harish_sc')
