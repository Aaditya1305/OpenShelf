# Testing and Debugging

Libraries and tools for running tests and inspecting why a program failed.

Entries follow the [resource template](../../templates/resource-template.md). Names are trademarks of their owners.

## Playwright

- Official Website: https://playwright.dev/
- Category: Testing and Debugging
- Type: Library
- Pricing: Free
- License: Apache-2.0
- Platforms: Windows, macOS, Linux
- Documentation: https://playwright.dev/docs/intro

### Description

Playwright is a browser automation library for end-to-end tests. One API drives Chromium, Firefox, and WebKit, and a failing test can save a trace you open later. Microsoft maintains the project under the Apache License 2.0. It is a test library you add to a repository, not a paid hosted test cloud.

### Key Features

- Cross-browser automation from one API
- Traces that record a failing test
- Test runner and code generator
- Apache-2.0 license

### Best For

Teams that want to check what happens when someone uses their website. A test can open the site in a browser, add an item to a cart, and check that it appears before you release an update.

### Last Verified

2026-12-03

## pytest

- Official Website: https://pytest.org/
- Category: Testing and Debugging
- Type: Library
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.pytest.org/

### Description

pytest is a Python test framework. A test is a function, and a failure uses Python's normal `assert` statement. Fixtures set up the things a test needs, and plugins add coverage, parallel runs, and other workflow. The project is MIT-licensed.

### Key Features

- Plain `assert` statements in tests
- Fixtures for setup and teardown
- A large plugin ecosystem
- MIT license

### Best For

Python developers who want a single test runner for unit tests and broader automated checks.

### Last Verified

2026-12-03

## Jest

- Official Website: https://jestjs.io/
- Category: Testing and Debugging
- Type: Library
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://jestjs.io/docs/getting-started

### Description

Jest is a JavaScript test runner used for unit and component tests. It includes assertions, mocks, and a watch mode that reruns affected tests. The project is MIT-licensed. It runs in Node.js. It is not a browser farm or a paid cloud service.

### Key Features

- Test runner with assertions and mocks
- Watch mode for local development
- Snapshot tests for rendered output
- MIT license

### Best For

JavaScript and TypeScript developers writing unit or component tests in Node.js.

### Last Verified

2026-12-03

## Cypress

- Official Website: https://www.cypress.io/
- Category: Testing and Debugging
- Type: Library
- Pricing: Freemium
- License: MIT for the test runner; Cypress Cloud is a separate paid service
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.cypress.io/

### Description

Cypress runs end-to-end and component tests in a browser and records each command so you can inspect a failure. The open-source test runner is MIT-licensed. Cypress Cloud stores recordings and related team reports as a paid service. That cloud product is not included in the MIT license of the test runner.

### Key Features

- Browser tests with a command log you can step through
- Component and end-to-end tests in the open-source runner
- Runs locally and in CI without the paid cloud
- Optional Cypress Cloud for stored recordings and team features

### Best For

Web developers who want browser tests with a visual command log, and who can decide later whether the paid cloud is useful.

### Last Verified

2026-12-03

## Chrome DevTools

- Official Website: https://developer.chrome.com/docs/devtools
- Category: Testing and Debugging
- Type: Browser tools
- Pricing: Free
- License: BSD-3-Clause for the DevTools frontend in Chromium; Google Chrome itself is proprietary
- Platforms: Windows, macOS, Linux, ChromeOS
- Documentation: https://developer.chrome.com/docs/devtools

### Description

Chrome DevTools is the set of panels in Chrome and Chromium for inspecting the DOM, network calls, performance, and JavaScript. The DevTools frontend developed in the Chromium project is open source under the BSD-3-Clause license. Google Chrome, the browser most people install, is proprietary. Using DevTools inside Chrome does not make Chrome open source.

### Key Features

- Element, console, network, and performance panels
- JavaScript debugger in the browser
- Ships with Chrome and with Chromium
- DevTools frontend in Chromium is BSD-3-Clause

### Best For

Web developers debugging what the browser actually loaded, including layout, network, and scripts.

### Last Verified

2026-12-03

## Wireshark

- Official Website: https://www.wireshark.org/
- Category: Testing and Debugging
- Type: Desktop application
- Pricing: Free
- License: GPL-2.0-or-later
- Platforms: Windows, macOS, Linux
- Documentation: https://www.wireshark.org/docs/

### Description

Wireshark captures packets on a network interface and lets you filter them. Developers use it when an application log is not enough to see what was sent on the wire. The application is free software under GPL-2.0-or-later. Capturing traffic on a network you do not administer can break the law or your organization's rules. The license does not grant that permission.

### Key Features

- Live capture and offline analysis of packet files
- Display filters for protocols
- Deep decoding of common network protocols
- GPL-2.0-or-later license

### Best For

Developers debugging a protocol or an API at the packet level, on a network they are allowed to capture.

### Last Verified

2026-12-03

## GDB

- Official Website: https://sourceware.org/gdb/
- Category: Testing and Debugging
- Type: Command-line tool
- Pricing: Free
- License: GPL-3.0-or-later
- Platforms: Linux, macOS, and other systems supported by the GNU project
- Documentation: https://sourceware.org/gdb/documentation/

### Description

GDB, the GNU Debugger, inspects a running or crashed native program. You set breakpoints, step through code, and read variables. It is part of the GNU project and is licensed under GPL-3.0-or-later. Many IDE debuggers talk to GDB, or to a different debugger, behind the scenes. This entry is the command-line debugger itself.

### Key Features

- Breakpoints, watchpoints, and step control
- Inspection of crashes from a core dump
- Remote debugging
- GPL-3.0-or-later license

### Best For

Developers debugging compiled languages such as C and C++, especially on Linux.

### Last Verified

2026-12-03
