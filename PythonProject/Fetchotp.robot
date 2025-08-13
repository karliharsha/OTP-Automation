*** Settings ***
Library    OtpLibrary.py
Library    SeleniumLibrary

*** Variables ***
${BROWSER}    Chrome
${URL}       http://127.0.0.1:5000/

*** Test Cases ***
Fetch OTP From Email
    ${EMAIL}=    Get Email
    ${PASSWORD}=    Get Password

    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window

    Wait Until Element Is Visible    xpath=//input[@name='name']    timeout=10s
    Input Text     xpath=//input[@name='name']     Harshavardhan
    Input Text     xpath=//input[@name='email']     ${EMAIL}
    Click Button    xpath=//button[@type='submit']

    Sleep    5

    ${otp}=    Fetch Otp    ${EMAIL}    ${PASSWORD}
    Log To Console    OTP received: ${otp}
    Wait Until Element Is Visible    xpath=//input[@name='otp']    timeout=10s
    Input Text     xpath=//input[@name='otp']    ${otp}
    Click Button    //button[@type='submit']

    Wait Until Element Is Visible    xpath=//div[text()='Registration successful!']    timeout=10s
    Element Text Should Be           xpath=//div[text()='Registration successful!']    Registration successful!
    Close Browser

Trying with incorrect otp
    ${EMAIL}=    Get Email
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window

    Wait Until Element Is Visible    xpath=//input[@name='name']    timeout=10s
    Input Text     xpath=//input[@name='name']     Harshavardhan
    Input Text     xpath=//input[@name='email']     ${EMAIL}
    Click Button    xpath=//button[@type='submit']

    Sleep    5

    ${otp}=    Random Otp
    Log To Console    OTP received: ${otp}
    Wait Until Element Is Visible    xpath=//input[@name='otp']    timeout=10s
    Input Text     xpath=//input[@name='otp']    ${otp}
    Click Button    //button[@type='submit']

    # You may want to check for an error message here instead of success
    Wait Until Element Is Visible    xpath=//div[text()='Registration successful!']    timeout=10s
    Element Text Should Be           xpath=//div[text()='Registration successful!']    Registration successful!
    Close Browser