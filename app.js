document.getElementById('reservation-form').addEventListener('submit', async function(event) {
    event.preventDefault();

    const formData = {
        'name': document.getElementById('name').value,
        'vehicle-type': document.getElementById('vehicle-type').value,
        'plate-number': document.getElementById('plate-number').value,
        'start-time': document.getElementById('start-time').value,
        'end-time': document.getElementById('end-time').value,
    };
    const response = await fetch('http://localhost:5000/book-slot', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(formData)
    });

    const result = await response.json();

    if (response.status === 201) {
        document.getElementById('feedback').innerText = "Booking successful!";
        document.getElementById('receipt').innerHTML = `
            <h2>Parking Receipt</h2>
            <p>Name: ${formData.name}</p>
            <p>Vehicle Type: ${formData['vehicle-type']}</p>
            <p>Plate Number: ${formData['plate-number']}</p>
            <p>Start Time: ${formData['start-time']}</p>
            <p>End Time: ${formData['end-time']}</p>
            <p>Slot: ${result.slot_id}</p>
        `;
    } else {
        document.getElementById('feedback').innerText = result.error || "Parking slot not available.";
    }
});
