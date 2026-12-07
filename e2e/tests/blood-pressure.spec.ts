import { test, expect } from '@playwright/test';

test.describe('Blood Pressure Calculator', () => {

    test.beforeEach(async ({ page }) => {
        await page.goto('/');
    });

    test('should display the calculator title', async ({ page }) => {
        await expect(page.getByRole('heading', { name: 'BP Category Calculator'})).toBeVisible();

        await expect(page.getByRole('spinbutton', { name: 'Systolic'})).toBeVisible();

        await expect(page.getByRole('spinbutton', { name: 'Diastolic'})).toBeVisible();
        
        await expect(page.getByRole('img', { name: 'Blood pressure chart'})).toBeVisible();

        await expect(page.locator('#bp-marker')).toHaveCount(0);
    });
    // test('should calculate blood pressure correctly', async ({ page }) => {
    //     await page.goto('/');

    //     await page.fill('#BP_Systolic', '120');
    //     await page.fill('#BP_Diastolic', '80');
    //     await page.getByRole('button', { name: 'Submit' }).click();

    //     await expect(
    //         page.locator('#form1').getByText('Pre-High Blood Pressure', { exact: true })
    //     ).toBeVisible();
    // });

    test('should display low blood pressure', async ({ page }) => {
        await page.goto('/');

        await page.getByRole('spinbutton', { name: 'Systolic'}).fill('85');
        await page.getByRole('spinbutton', { name: 'Diastolic'}).fill('55');

        await page.getByRole('button', { name: 'Submit' }).click();

        await expect(
            page.locator('#form1').getByText('Low Blood Pressure', { exact: true })
        ).toBeVisible();

        await expect(page.locator('#bp-marker')).toBeVisible();
        await expect(page.locator('#bp-marker')).toHaveAttribute('transform', 'translate(127.5 220)');
    });

    test('should display ideal blood pressure', async ({ page }) => {
        await page.goto('/');

        await page.getByRole('spinbutton', { name: 'Systolic'}).fill('110');
        await page.getByRole('spinbutton', { name: 'Diastolic'}).fill('70');

        await page.getByRole('button', { name: 'Submit' }).click();

        await expect(
            page.locator('#form1').getByText('Ideal Blood Pressure', { exact: true })
        ).toBeVisible();

        await expect(page.locator('#bp-marker')).toBeVisible();
        await expect(page.locator('#bp-marker')).toHaveAttribute('transform', 'translate(210 170)');
    });

    test('should display pre-high blood pressure', async ({ page }) => {
        await page.goto('/');

        await page.getByRole('spinbutton', { name: 'Systolic'}).fill('120');
        await page.getByRole('spinbutton', { name: 'Diastolic'}).fill('80');

        await page.getByRole('button', { name: 'Submit' }).click();

        await expect(
            page.locator('#form1').getByText('Pre-High Blood Pressure', { exact: true })
        ).toBeVisible();

        await expect(page.locator('#bp-marker')).toBeVisible();
        await expect(page.locator('#bp-marker')).toHaveAttribute('transform', 'translate(265 150)');
    });

    test('should display high blood pressure', async ({ page }) => {
        await page.goto('/');

        await page.getByRole('spinbutton', { name: 'Systolic'}).fill('140');
        await page.getByRole('spinbutton', { name: 'Diastolic'}).fill('90');

        await page.getByRole('button', { name: 'Submit' }).click();

        await expect(
            page.locator('#form1').getByText('High Blood Pressure', { exact: true })
        ).toBeVisible();

                await expect(page.locator('#bp-marker')).toBeVisible();
        await expect(page.locator('#bp-marker')).toHaveAttribute('transform', 'translate(320 110)');
   });

    test('should reject invalid systolic input', async ({ page }) => {
        await page.goto('/');

        await page.getByRole('spinbutton', { name: 'Systolic'}).fill('200');
        await page.getByRole('spinbutton', { name: 'Diastolic'}).fill('80');

        await page.getByRole('button', { name: 'Submit' }).click();

        await expect(
            page.locator('#form1').getByText('Invalid Systolic Value', { exact: true })
        ).toBeVisible();

        await expect(page.locator('#bp-marker')).toHaveCount(0);
   }); 

    test('should reject invalid diastolic input', async ({ page }) => {
        await page.goto('/');

        await page.getByRole('spinbutton', { name: 'Systolic'}).fill('140');
        await page.getByRole('spinbutton', { name: 'Diastolic'}).fill('101');

        await page.getByRole('button', { name: 'Submit' }).click();

        await expect(
            page.locator('#form1').getByText('Invalid Diastolic Value', { exact: true })
        ).toBeVisible();

        await expect(page.locator('#bp-marker')).toHaveCount(0);
   }); 

       test('should reject invalid blood pressure values', async ({ page }) => {
        await page.goto('/');

        await page.getByRole('spinbutton', { name: 'Systolic'}).fill('90');
        await page.getByRole('spinbutton', { name: 'Diastolic'}).fill('100');

        await page.getByRole('button', { name: 'Submit' }).click();

        await expect(
            page.locator('#form1').getByText('Systolic must be greater than Diastolic', { exact: true })
        ).toBeVisible();

        await expect(page.locator('#bp-marker')).toHaveCount(0);
   }); 
});