extends Control

@onready var title_label: Label = $CenterContainer/VBoxContainer/TitleLabel
@onready var counter_label: Label = $CenterContainer/VBoxContainer/CounterLabel

var click_count := 0


func _ready() -> void:
	title_label.text = "Welcome to Godot"
	_update_counter()


func _on_button_pressed() -> void:
	click_count += 1
	_update_counter()


func _update_counter() -> void:
	counter_label.text = "Button pressed %d time%s" % [
		click_count,
		"" if click_count == 1 else "s",
	]
