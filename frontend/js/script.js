function bookHotel(hotelName)
{
    localStorage.setItem("hotel", hotelName);

    alert("Selected Hotel : " + hotelName);

    window.location.href="payment.html";
}