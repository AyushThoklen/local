Feature: Account deletion
  Scenario: Delete account with password and confirmation
    Given I am logged in
    When I enter my correct password and type DELETE
    Then my account is deleted and my session ends
