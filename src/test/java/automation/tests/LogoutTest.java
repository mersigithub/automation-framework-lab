package automation.tests;

import automation.base.BaseTest;
import automation.utils.ConfigReader;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.openqa.selenium.support.ui.ExpectedConditions;
import java.time.Duration;

public class LogoutTest extends BaseTest {

    @Test
    public void logoutTest() {
        driver.get(ConfigReader.get("baseUrl"));

        // login first
        driver.findElement(By.id("username")).sendKeys("tomsmith");
        driver.findElement(By.id("password")).sendKeys("SuperSecretPassword!");
        driver.findElement(By.cssSelector("button[type='submit']")).click();

        // ✅ Explicit wait before clicking logout
        WebDriverWait wait = new WebDriverWait(driver, Duration.ofSeconds(10));
        WebElement logoutBtn = wait.until(
            ExpectedConditions.elementToBeClickable(By.cssSelector("a.button.secondary.radius"))
        );
        logoutBtn.click();
    }
}