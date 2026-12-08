Feature: Google social login
  Scenario: User starts Google login when OAuth is configured
    Given Google OAuth credentials are configured
    When the user selects Continue with Google
    Then the browser is redirected to Google's authorization page

  Scenario: OAuth is not configured
    Given Google OAuth credentials are missing
    When the user opens the Google login route
    Then the application explains that OAuth is not configured
