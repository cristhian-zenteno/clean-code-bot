class Order {
    /**
     * @param {string[]} items
     * @param {string} paymentMethod
     * @param {string} type
     */
    constructor(items, paymentMethod, type) {
        this.items = items;
        this.paymentMethod = paymentMethod;
        this.type = type;
    }
}

class PaymentProcessor {
    /**
     * @param {string} paymentMethod
     */
    constructor(paymentMethod) {
        this.paymentMethod = paymentMethod;
    }

    processPayment() {
        if (this.paymentMethod === 'credit') {
            console.log("Procesando pago con tarjeta...");
        } else if (this.paymentMethod === 'paypal') {
            console.log("Redirigiendo a PayPal...");
        }
    }
}

class Database {
    saveOrder(order) {
        console.log("Guardando orden en la base de datos...");
    }
}

class NotificationHandler {
    /**
     * @param {string} type
     */
    constructor(type) {
        this.type = type;
    }

    sendNotification() {
        if (this.type === 'digital') {
            console.log("Enviando enlace de descarga por email...");
        } else {
            console.log("Creando etiqueta de envío para producto físico...");
        }
    }
}

class OrderProcessor {
    /**
     * @param {Order} order
     * @param {PaymentProcessor} paymentProcessor
     * @param {Database} database
     * @param {NotificationHandler} notificationHandler
     */
    constructor(order, paymentProcessor, database, notificationHandler) {
        this.order = order;
        this.paymentProcessor = paymentProcessor;
        this.database = database;
        this.notificationHandler = notificationHandler;
    }

    validateOrder() {
        if (this.order.items.length > 0) {
            console.log("Validando stock...");
            return true;
        }
        return false;
    }

    processOrder() {
        if (this.validateOrder()) {
            this.paymentProcessor.processPayment();
            this.database.saveOrder(this.order);
            this.notificationHandler.sendNotification();
        } else {
            console.log("La orden no es válida.");
        }
    }
}

// Usage example
const order = new Order(['Laptop'], 'credit', 'physical');
const paymentProcessor = new PaymentProcessor(order.paymentMethod);
const database = new Database();
const notificationHandler = new NotificationHandler(order.type);
const orderProcessor = new OrderProcessor(order, paymentProcessor, database, notificationHandler);
orderProcessor.processOrder();