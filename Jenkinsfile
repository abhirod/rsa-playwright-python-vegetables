pipeline {
    agent any

    options {
        timeout(time: 30, unit: 'MINUTES')
        timestamps()
    }

    parameters {
        booleanParam(
            name: 'RUN_PRODUCT_SUITE',
            defaultValue: true,
            description: 'Run tests in tests/product (10 tests)'
        )
        booleanParam(
            name: 'RUN_CART_SUITE',
            defaultValue: true,
            description: 'Run tests in tests/cart (5 tests)'
        )
        booleanParam(
            name: 'PUBLISH_JUNIT_REPORT',
            defaultValue: true,
            description: 'Publish JUnit results for selected suites (up to 15 tests: 10 product, 5 cart)'
        )
        booleanParam(
            name: 'PUBLISH_ALLURE_REPORT',
            defaultValue: true,
            description: 'Build and archive the Allure report for selected suites (up to 15 tests: 10 product, 5 cart)'
        )
    }

    stages {
        stage('Validate selection') {
            steps {
                script {
                    if (!params.RUN_PRODUCT_SUITE && !params.RUN_CART_SUITE) {
                        error('Select at least one test suite to run.')
                    }
                }
            }
        }

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                bat '''
                    @echo off
                    if exist allure-results rmdir /s /q allure-results
                    if exist junit-results rmdir /s /q junit-results
                    if exist allure-report rmdir /s /q allure-report
                    mkdir junit-results
                    python -m venv .venv
                    if errorlevel 1 exit /b %ERRORLEVEL%
                    .venv\\Scripts\\python.exe -m pip install -r requirements.txt
                    if errorlevel 1 exit /b %ERRORLEVEL%
                    .venv\\Scripts\\python.exe -m playwright install chromium
                '''
            }
        }

        stage('Product suite') {
            when {
                expression { params.RUN_PRODUCT_SUITE }
            }
            steps {
                bat '''
                    @echo off
                    call .venv\\Scripts\\activate.bat
                    if errorlevel 1 exit /b %ERRORLEVEL%
                    python -m pytest ^
                        --env=ci ^
                        -o "addopts=--alluredir=allure-results --tracing=retain-on-failure" ^
                        --junitxml=junit-results\\product.xml ^
                        tests\\product
                '''
            }
        }

        stage('Cart suite') {
            when {
                expression { params.RUN_CART_SUITE }
            }
            steps {
                bat '''
                    @echo off
                    call .venv\\Scripts\\activate.bat
                    if errorlevel 1 exit /b %ERRORLEVEL%
                    python -m pytest ^
                        --env=ci ^
                        -o "addopts=--alluredir=allure-results --tracing=retain-on-failure" ^
                        --junitxml=junit-results\\cart.xml ^
                        tests\\cart
                '''
            }
        }
    }

    post {
        always {
            script {
                if (params.PUBLISH_JUNIT_REPORT) {
                    if (fileExists('junit-results/product.xml') || fileExists('junit-results/cart.xml')) {
                        junit testResults: 'junit-results/*.xml'
                    } else {
                        echo 'JUnit report was requested, but no pytest JUnit XML files were produced.'
                    }
                }

                if (params.PUBLISH_ALLURE_REPORT) {
                    if (fileExists('allure-results')) {
                        bat 'call npx --yes allure@3.34.0 awesome allure-results --single-file -o allure-report'
                        archiveArtifacts artifacts: 'allure-report/**', fingerprint: true
                    } else {
                        echo 'Allure report was requested, but pytest did not create allure-results.'
                    }
                }
            }
        }
    }
}
