package automation.base;

import automation.utils.ConfigReader;
import automation.utils.DriverFactory;
import automation.utils.ScreenshotUtils;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.TestInfo;
import org.openqa.selenium.WebDriver;

public class BaseTest {
    protected WebDriver driver;

    @BeforeEach
    public void setUp() {
        driver = DriverFactory.createDriver();
        driver.get(ConfigReader.get("baseUrl"));
    }

    @AfterEach
    public void tearDown(TestInfo testInfo) {
        ScreenshotUtils.captureOnFailure(driver, testInfo);
       // if (driver != null) {
         //   driver.quit();
        //}
    }
}