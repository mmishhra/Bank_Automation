@story_101
Feature: Login Functionality
  As a user of ParaBank
  I want to be able to login to my account
  So that I can manage my finances

  Scenario: Successful login with valid credentials
    Given the user is on the login page
    When the user enters valid username and password
    And the user clicks the login button
    Then the user should be redirected to the accounts overview page
    And the logout link should be visible
