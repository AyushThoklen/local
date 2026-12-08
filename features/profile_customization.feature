Feature: Profile customization
  Scenario: Save a profile
    Given I am logged in
    When I update my display name and bio
    Then my updated profile is returned by the profile API
