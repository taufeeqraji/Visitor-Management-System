$("#visitor_checkout").flatpickr({
    enableTime: true,
    dateFormat: "d-m-Y H:i",
    minDate: "today",
    onOpen: function(selectedDates, dateStr, instance) {
        const now = new Date();
        instance.setDate(now);
    }
});
