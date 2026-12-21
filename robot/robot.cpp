#include <iostream>
#include <boost/asio.hpp>

using namespace boost::asio;

int main() {
    io_context io;

    serial_port serial(io, "COM11");

    serial.set_option(serial_port_base::baud_rate(9600));

    std::cout << "Connecte !" << std::endl;

    write(serial, buffer("Hello, Arduino!\n"));

    streambuf response;
    read_until(serial, response, '\n');

    std::istream input(&response);
    std::string message;

    std::getline(input, message);

    std::cout << "Recu : " << message << std::endl;

    serial.close();
}