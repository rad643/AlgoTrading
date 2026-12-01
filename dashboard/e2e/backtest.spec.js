import { test, expect } from '@playwright/test'

test('runs and displays a backtest', async ( {page} ) => {

    // Playwright fixture `page` represents a browser tab; `page` interacts with the browser
 
    await page.goto('http://localhost:5173')  // open the dashboard

    const summaryRows = page.locator('.summary-table tr') // `summaryRows` holds the current rows in Summary table
    await expect(summaryRows.first()).toBeVisible() // wait until the table has loaded
    const beforePage = await summaryRows.count() // e.g. 2: header + 1 old run

    // ...fill the form, click Run backtest...
    await page.getByLabel('Asset/Ticker').fill('AAPL') 
    await page.getByLabel('Strategy').selectOption('Mean Reversion') 
    await page.getByLabel('Initial Cash').fill('5000')
    await page.getByLabel('Timeframe').selectOption('1Day')
    await page.getByLabel('Start date').fill('2024-01-16')        
    await page.getByLabel('End date').fill('2026-01-13')
    await page.getByLabel('Limit').fill('1000')
    await page.getByLabel('Slippage').fill('0.0005')
    await page.getByLabel('Comission').fill('0.005')              
    await page.getByLabel('Position Size').selectOption('0.2')    
    await page.getByRole('button', { name: '▶ Run backtest' }).click()

    const afterPage = beforePage + 1 // the new row `page` generated 
    await expect(summaryRows).toHaveCount(afterPage) // waits until the new row appears

} )