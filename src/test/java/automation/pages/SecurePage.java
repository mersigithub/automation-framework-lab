package automation.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

public class SecurePage {

    private WebDriver driver;

    private By flashMessage = By.id("flash");
    private By logoutButton = By.cssSelector("a.button.secondary.radius");

    public SecurePage(WebDriver driver) {
        this.driver = driver;
    }

    public String getMessage() {
        return driver.findElement(flashMessage).getText();
    }

    public void logout() {
        driver.findElement(logoutButton).click();
    }
}