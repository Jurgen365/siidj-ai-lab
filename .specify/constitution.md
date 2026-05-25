## Application Architecture and Technology Stack
All desktop applications within the project MUST follow the standard architecture, technology stack, and framework conventions defined below.
### Technology Stack
- Applications MUST be developed using Java 1.5.
- The graphical user interface (GUI) MUST be implemented using Swing.
### Layered Architecture
#### View Layer
- The View classes MUST extend `com.deceval.siidj.siidwinutilities.PadreWin`.
- The View classes MUST implement `java.awt.event.ActionListener`.
- The View is responsible for managing user interaction and delegating actions to the Controller.
View MUST NOT contain business logic
#### Controller Layer
- The Controller classes MUST extend `com.deceval.siidj.siidwinutilities.ControllerCommon`.
- The Controller is responsible for handling business flow logic and coordinating between the View and underlying services.
### Packaging Convention
- All application classes MUST be located under the package:
  `com.deceval.siidj.accionesapl`
### UI Layout Standard
- The layout of user interfaces MUST be implemented using JGoodies Forms.
- The following components MUST be used:
  - `FormLayout`
  - `PanelBuilder`
  - `CellConstraints`
### Data Binding Standard
- Data binding between UI components and models MUST be implemented using JGoodies Binding.
- The following components MUST be used:
  - `SelectionInList`
  - `ValueModel`
  - `PresentationModel` or `CommonAdapter`
### SIIDJ Framework Utilities
- The following SIIDJ utilities MUST be used as standard components across the application:
  - `MiniFramework`
  - `BaseTable`
  - `BaseTableModel`
  - `SIIDTextField`
  - `SIIDComboBox`
  - `TextCellEditor`
  - `DecimalDocument`
  - `ListElement`
  - `SIIDWinUtilitiesConstants`
- These components MUST be preferred over custom implementations to ensure consistency, maintainability, and integration with the SIIDJ framework.
### Button Inheritance and Event Handling Standard

All View classes that extend `PadreWin` MUST respect the button inheritance and event handling behavior defined by `BotonesWin`.

#### Inherited Buttons
- `PadreWin` inherits from `BotonesWin`, which declares and automatically registers the following buttons using `addActionListener(this)`:
  - `grabarBtn`
  - `aceptarBtn`
  - `validarBtn`
  - `cancelarBtn`
  - `nuevoBtn`
  - `limpiarBtn`
  - `salirBtn`
  - `eliminarBtn`
#### Critical Rule: Listener Registration
- The buttons `limpiarBtn` and `salirBtn` are ALREADY registered with `addActionListener(this)` by `BotonesWin`.
- Under NO circumstances should these buttons be registered again in the View class.
- The only allowed modification is to set their action command during UI 

initialization:
```java
limpiarBtn.setActionCommand("...");
salirBtn.setActionCommand("...");
### View Constructor Pattern (Critical - NullPointerException Prevention)

All View classes extending `PadreWin` MUST strictly follow the constructor and initialization pattern defined below to prevent `NullPointerException` and inconsistent UI state.

#### Framework Behavior
- `PadreWin` invokes the overridable method `buildMiddlePanel()` from within its own constructor.
- This invocation occurs BEFORE the subclass fields are initialized.
- As a consequence, any access to uninitialized fields inside `buildMiddlePanel()` will result in runtime errors.

#### Mandatory Guard Clause
- All implementations of `buildMiddlePanel()` MUST include a guard clause at the beginning of the method:

```java
public JComponent buildMiddlePanel() {
    if (theCt == null) {
        return super.buildMiddlePanel();
    }
    initializeUI();
    centerPanel.getPanel().removeAll();
    centerPanel.add(mainPanel(), cc.xy(1, 1, "fill,top"));
    return centerPanel.getPanel();
}
### UI Layout Pattern Standard

All View implementations MUST follow a consistent layout structure to ensure visual uniformity, usability, and maintainability across the application.

#### Main Panel Structure

- The `mainPanel()` MUST use the following `FormLayout`:

```java
FormLayout("2dlu,fill:pref:grow,2dlu", "2dlu,pref:grow,4dlu,pref,2dlu")

### Table Component Pattern Standard
All table implementations MUST follow the standardized pattern based on `BaseTable` and `BaseTableModel` to ensure consistency, usability, and maintainability.

#### Table and Model Definition
- All tables MUST be implemented using `BaseTable`.
- Each table MUST define its own inner static model class extending `BaseTableModel`.

```java
static class XxxBTM extends BaseTableModel {
    // Implementation
}

### Code Style Restrictions

All code MUST adhere to strict readability, type safety, and maintainability standards. The following constructions are explicitly prohibited.

#### Prohibited: Ternary Null Handling for Numeric Conversion

- The use of ternary operators for null handling and primitive conversion is NOT allowed.

### Layered Architecture and Request Flow Standard

All applications MUST follow the defined multi-layer architecture to ensure separation of concerns, scalability, and maintainability.

#### Architectural Layers

The system is composed of the following mandatory layers:

- **Level 1: Presentation Layer (Client)**
  - Responsible for user interaction.
  - Implemented using Swing (Vista).
  - Delegates all actions to the Controller.

- **Level 2: Controller Layer (Client-side)**
  - Handles user events and application flow logic.
  - Invokes the Service Object (SO).
  - Acts as the bridge between the View and remote services.

- **Level 3: Service Object Layer (Remote EJB)**
  - Exposes business operations remotely.
  - Receives requests from the Controller.
  - Delegates processing to server-side components.

- **Level 4: Server Layer (Umbrella / Facade)**
  - Provides a unified interface to business logic.
  - Coordinates and orchestrates calls to managers.

- **Level 5: Server Layer (Manager / DAO)**
  - Responsible for business rules and data access.
  - Executes persistence operations against the database.

#### Request Flow (End-to-End)

All interactions MUST follow this sequence:

1. The user interacts with the **Presentation Layer (View)**  
2. The View delegates the action to the **Controller**  
3. The Controller invokes the **Service Object (Remote EJB)**  
4. The Service Object calls the **Umbrella / Facade layer**  
5. The Facade delegates to the **Manager / DAO layer**  
6. The Manager/DAO executes business logic and database operations  
7. The result is returned back through the same layers:

   - Manager/DAO → Facade  
   - Facade → Service Object  
   - Service Object → Controller  
   - Controller → View  

8. The View updates the UI with the response

#### Architectural Constraints

- Direct communication between non-adjacent layers is NOT allowed.
- The Presentation Layer MUST NOT access the database directly.
- Business logic MUST reside only in the Server layers (Facade/Manager).
- Controllers MUST NOT contain persistence logic.

#### Compliance Requirement

- All implementations MUST respect this architecture.
- Any violation (e.g., bypassing layers) is strictly prohibited.
- Compliance MUST be enforced during code review.

### Code Documentation and Change Tracking Standard

All source code MUST include standardized documentation headers and explicit change tracking to ensure maintainability, traceability, and auditability.

#### Mandatory Class Header

- Every new class MUST include a documentation header at the beginning of the file with the following information:

  - Creation date  
  - Author  
  - Purpose of the class  

✅ Required format:

```java
/**
 * Fecha: YYYY-MM-DD
 * Author: Nombre del autor
 * Propósito: Descripción clara de la responsabilidad de la clase
 */

### Exception Handling and Logging Standard

All applications MUST implement a standardized exception handling and logging strategy to ensure traceability, system stability, and proper error propagation to the client.

#### Server-Side Logging

- All exceptions MUST be logged on the server.
- Logging MUST include:

  - Exception message  
  - Stack trace  
  - Context information (class, method, input data if applicable)

- Under NO circumstances should exceptions be silently ignored.

#### Exception Handling

- All exceptions MUST be properly handled (controlled exceptions).
- Uncontrolled exception propagation (unhandled runtime errors) is NOT allowed.

- Each layer MUST:
  - Catch exceptions where appropriate  
  - Add contextual information  
  - Re-throw or transform the exception according to the architecture  

#### Error Propagation to Client

- All exceptions MUST be propagated back to the client layer in a controlled and standardized way.

- The response to the client MUST:

  - Avoid exposing internal implementation details (e.g., stack traces)
  - Provide a clear and meaningful error message
  - Use standardized error codes when applicable

#### Layered Exception Flow

- Exceptions MUST follow the same architectural flow as the request:

  - Manager/DAO → Facade → Service Object → Controller → View  

- Each layer MUST ensure:
  - Proper logging (server-side)  
  - Meaningful transformation of the exception  
  - Consistent propagation  

#### Client-Side Handling

- The Controller MUST handle received exceptions and:
  - Interpret error codes/messages  
  - Notify the View  

- The View MUST:
  - Display user-friendly messages  
  - Prevent application crashes  

#### Compliance Requirement

- All exception handling MUST comply with this standard.
- Missing logs, unhandled exceptions, or direct exposure of internal errors to the client are considered critical violations.
- Compliance MUST be enforced during code review.
