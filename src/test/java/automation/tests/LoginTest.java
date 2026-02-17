package automation.tests;

import automation.base.BaseTest;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;
import java.time.Duration;

import static org.junit.jupiter.api.Assertions.assertTrue;

public class LoginTest extends BaseTest {

    @Test
    public void validLoginTest() {
        System.out.println("Navigated to: " + driver.getCurrentUrl());

        // Simulate wrong credentials
        driver.findElement(By.id("username")).sendKeys("wrong_user");
        driver.findElement(By.id("password")).sendKeys("wrong_pass");
        driver.findElement(By.cssSelector("button[type='submit']")).click();

        // Wait for the flash message to appear
        WebDriverWait wait = new WebDriverWait(driver, Duration.ofSeconds(5));
        String message = wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("flash"))).getText();

        System.out.println("Flash message: " + message);

        // Force a failing assertion if message contains "Your username is invalid!"
        assertTrue(message.contains("Your username is invalid!"), "Expected login failure message not found");
    }
}


// Intentionally failed to test 
/*package automation.tests;

import automation.base.BaseTest;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertTrue; // make sure this is imported

public class LoginTest extends BaseTest {

    @Test
    public void validLoginTest() {
        // Navigate or simulate login
        System.out.println("Navigated to: " + driver.getCurrentUrl());

        // Simulate login logic if you want, e.g. fill username/password

        // Force a failure intentionally
        String message = "Login successful!"; // or get text from page
        assertTrue(message.contains("This message will never appear"), 
                   "Expected failure message not found");
    }
}*/