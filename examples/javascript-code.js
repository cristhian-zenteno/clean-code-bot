class OrderProcessor {
    processOrder(order) {
        
        if (order.items.length > 0) {
            console.log("Validando stock...");
            
            if (order.paymentMethod === 'credit') {
                console.log("Procesando pago con tarjeta...");
            } else if (order.paymentMethod === 'paypal') {
                console.log("Redirigiendo a PayPal...");
            }

            console.log("Guardando orden en la base de datos...");

            if (order.type === 'digital') {
                console.log("Enviando enlace de descarga por email...");
            } else {
                console.log("Creando etiqueta de envío para producto físico...");
            }
        }
    }
}

class GuestOrderProcessor extends OrderProcessor {
    processOrder(order) {
        throw new Error("Los invitados no pueden procesar órdenes"); 
    }
}

const processor = new OrderProcessor();
processor.processOrder({ 
    items: ['Laptop'], 
    paymentMethod: 'credit', 
    type: 'physical' 
});
