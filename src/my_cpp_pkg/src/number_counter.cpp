
#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/msg/int64.hpp"
#include <functional>
#include <memory>

class NumberCounterNode : public rclcpp::Node
{
public:
    NumberCounterNode() : Node("number_counter")
    {
        counter_ = 0;

        publisher_ = this->create_publisher<
            example_interfaces::msg::Int64>("number_count", 10);

        subscriber_ = this->create_subscription<
            example_interfaces::msg::Int64>(
                "number",
                10,
                std::bind(
                    &NumberCounterNode::callback_number,
                    this,
                    std::placeholders::_1
                )
            );
            RCLCPP_INFO(this->get_logger(), "Number counter has been started.");
    }

private:
    void callback_number(
        const example_interfaces::msg::Int64::SharedPtr msg)
    {
        counter_ += msg->data;

        auto new_msg = example_interfaces::msg::Int64();
        new_msg.data = counter_;

        publisher_->publish(new_msg);
    }

    int64_t counter_;

    rclcpp::Publisher<example_interfaces::msg::Int64>::SharedPtr publisher_;
    rclcpp::Subscription<example_interfaces::msg::Int64>::SharedPtr subscriber_;
};

int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<NumberCounterNode>();
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}
