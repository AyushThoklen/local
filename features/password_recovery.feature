Feature: Password recovery
  Scenario: Reset password with a valid token
    Given I requested a password reset
    When I submit a new password using a valid token
    Then I can log in using the new password
