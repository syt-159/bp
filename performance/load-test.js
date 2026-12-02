import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  vus: 10, // Number of virtual users
  duration: '30s', // Duration of the test
  thresholds: {
    http_req_duration: ['p(95)<500'], // 95% of requests should be below 500ms
    http_req_failed: ['rate<0.01'], // Less than 1% of requests should fail 
    checks: ['rate>0.99'], // At least 95% of checks should pass
    },
};

const BASE_URL = __ENV.BASE_URL ||
    'https://bp-calculator-syt159-staging.azurewebsites.net'; // Replace with your application's URL

export default function () {
    const response = http.get(BASE_URL);

    // Check if the response status is 200
    check(response, {
        'status is 200': (r) => r.status === 200,
        'calculator page is displayed': (r) => 
            typeof r.body === 'string' && 
        r.body.includes('BP Category Calculator'),
    });

    sleep(1); // Simulate user think time
}