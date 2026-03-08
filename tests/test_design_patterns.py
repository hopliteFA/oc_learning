import pytest

from design_patterns.creational.singleton import (
    Borg,
    ConfigManager,
    Singleton,
)
from design_patterns.creational.factory import (
    ConcreteCreatorA,
    ConcreteCreatorB,
    ProductType,
    SimpleFactory,
)
from design_patterns.creational.abstract_factory import (
    DarkThemeFactory,
    LightThemeFactory,
    Theme,
)
from design_patterns.creational.builder import (
    Director,
    FluentHouseBuilder,
    House,
    HouseBuilder,
)
from design_patterns.creational.prototype import (
    Document,
    PrototypeRegistry,
    Rectangle,
)


class TestSingleton:
    def test_singleton_returns_same_instance(self):
        s1 = Singleton("value")
        s2 = Singleton()
        assert s1 is s2
        assert s1.value == "value"

    def test_config_manager_singleton(self):
        c1 = ConfigManager()
        c1.set("key", "value")
        c2 = ConfigManager()
        assert c1 is c2
        assert c2.get("key") == "value"

    def test_borg_shares_state(self):
        b1 = Borg()
        b1.value = "shared"
        b2 = Borg()
        assert b1.value == b2.value
        assert b1.__dict__ is b2.__dict__


class TestFactory:
    def test_simple_factory_creates_correct_products(self):
        product_a = SimpleFactory.create_product(ProductType.TYPE_A)
        product_b = SimpleFactory.create_product(ProductType.TYPE_B)

        assert "ConcreteProductA" in product_a.operation()
        assert "ConcreteProductB" in product_b.operation()

    def test_factory_method_subclasses(self):
        creator_a = ConcreteCreatorA()
        creator_b = ConcreteCreatorB()

        assert "ConcreteProductA" in creator_a.some_operation()
        assert "ConcreteProductB" in creator_b.some_operation()


class TestAbstractFactory:
    def test_light_theme_creates_light_components(self):
        factory = LightThemeFactory()
        button = factory.create_button()
        textfield = factory.create_textfield()

        assert "light" in button.render()
        assert "light" in textfield.render()

    def test_dark_theme_creates_dark_components(self):
        factory = DarkThemeFactory()
        button = factory.create_button()
        textfield = factory.create_textfield()

        assert "dark" in button.render()
        assert "dark" in textfield.render()


class TestBuilder:
    def test_house_builder_creates_house(self):
        builder = HouseBuilder()
        builder.set_walls("brick")
        builder.set_roof("pitched")
        builder.set_windows(4)
        builder.set_doors(2)

        house = builder.result
        assert house.walls == "brick"
        assert house.roof == "pitched"
        assert house.windows == 4
        assert house.doors == 2

    def test_director_builds_minimal_house(self):
        builder = HouseBuilder()
        director = Director()
        director.build_minimal_house(builder)

        house = builder.result
        assert house.walls == "wood"
        assert house.roof == "flat"

    def test_fluent_builder(self):
        house = (
            FluentHouseBuilder()
            .set_walls("stone")
            .set_roof("slate")
            .set_windows(6)
            .add_garage()
            .result
        )
        assert house.walls == "stone"
        assert house.roof == "slate"
        assert house.has_garage is True


class TestPrototype:
    def test_document_clone_is_different_object(self):
        doc1 = Document("Title", "Content", {"key": "value"})
        doc2 = doc1.clone()

        assert doc1 is not doc2
        assert doc1.title == doc2.title

    def test_document_deep_clone_independence(self):
        doc1 = Document("Title", "Content", {"key": "value"})
        doc2 = doc1.deep_clone()

        doc2.metadata["new_key"] = "new_value"
        assert "new_key" not in doc1.metadata

    def test_rectangle_clone(self):
        rect1 = Rectangle(10, 20, "red", 100, 50)
        rect2 = rect1.clone()

        assert rect1.x == rect2.x
        assert rect1.color == rect2.color
        assert rect1 is not rect2

    def test_prototype_registry(self):
        registry = PrototypeRegistry()
        rect = Rectangle(0, 0, "blue", 50, 50)
        registry.register("my_rect", rect)

        cloned = registry.clone("my_rect")
        assert cloned is not rect
        assert cloned.color == "blue"


class TestAdapter:
    def test_adapter_converts_interface(self):
        from design_patterns.structural.adapter import Adapter, Adaptee, Target

        adaptee = Adaptee()
        adapter = Adapter(adaptee)

        assert isinstance(adapter, Target)
        result = adapter.request()
        assert "TRANSLATED" in result


class TestBridge:
    def test_bridge_separates_abstraction_from_implementation(self):
        from design_patterns.structural.bridge import Radio, RemoteControl

        radio = Radio()
        remote = RemoteControl(radio)

        remote.toggle_power()
        assert radio.is_enabled() is True


class TestComposite:
    def test_composite_contains_children(self):
        from design_patterns.structural.composite import CompoundGraphic, Dot

        group = CompoundGraphic()
        dot1 = Dot(1, 2)
        dot2 = Dot(3, 4)
        group.add(dot1)
        group.add(dot2)

        assert len(group.get_children()) == 2


class TestDecorator:
    def test_decorator_adds_responsibility(self):
        from design_patterns.structural.decorator import (
            ConcreteComponent,
            ConcreteDecoratorA,
        )

        component = ConcreteComponent()
        decorated = ConcreteDecoratorA(component)

        assert "ConcreteDecoratorA" in decorated.operation()

    def test_data_source_decorator(self):
        from design_patterns.structural.decorator import (
            CompressionDecorator,
            EncryptionDecorator,
            FileDataSource,
        )

        source = FileDataSource("test.txt")
        encrypted = EncryptionDecorator(source)
        compressed = CompressionDecorator(encrypted)

        compressed.write("test data")
        result = compressed.read()
        assert "test data" in result


class TestFacade:
    def test_facade_simplifies_interface(self):
        from design_patterns.structural.facade import Computer

        computer = Computer()
        result = computer.start()
        assert "started" in result


class TestProxy:
    def test_proxy_controls_access(self):
        from design_patterns.structural.proxy import Proxy, RealSubject

        proxy = Proxy()
        proxy.set_access_level(0)
        assert "denied" in proxy.request()

        proxy.set_access_level(1)
        assert "denied" not in proxy.request()

    def test_virtual_proxy_lazy_creation(self):
        from design_patterns.structural.proxy import VirtualProxy

        proxy = VirtualProxy()
        assert proxy._real_subject is None
        proxy.request()
        assert proxy._real_subject is not None


class TestObserver:
    def test_observer_notifies_on_change(self):
        from design_patterns.behavioral.observer import (
            ConcreteObserverA,
            ConcreteSubject,
        )

        subject = ConcreteSubject()
        observer = ConcreteObserverA()
        subject.attach(observer)
        subject.state = 5

    def test_event_system_subscribe_notify(self):
        from design_patterns.behavioral.observer import EventSystem

        events = EventSystem()
        received = []

        def callback(data):
            received.append(data)

        events.subscribe("test", callback)
        events.publish("test", "hello")

        assert received == ["hello"]


class TestStrategy:
    def test_strategy_allows_swapping(self):
        from design_patterns.behavioral.strategy import (
            ConcreteStrategyA,
            ConcreteStrategyB,
            Context,
        )

        data = [3, 1, 2]
        context = Context(ConcreteStrategyA())
        assert context.do_something(data) == [1, 2, 3]

        context.strategy = ConcreteStrategyB()
        assert context.do_something(data) == [3, 2, 1]


class TestCommand:
    def test_command_can_undo(self):
        from design_patterns.behavioral.command import (
            Light,
            LightOffCommand,
            LightOnCommand,
            RemoteControl,
        )

        light = Light()
        remote = RemoteControl()

        remote.execute_command(LightOnCommand(light))
        assert light.is_on is True

        remote.execute_command(LightOffCommand(light))
        assert light.is_on is False

        remote.undo_last()
        assert light.is_on is True


class TestState:
    def test_state_changes_behavior(self):
        from design_patterns.behavioral.state import GumballMachine

        machine = GumballMachine(2)
        machine.insert_quarter()
        machine.turn_crank()


class TestTemplateMethod:
    def test_template_method_runs_algorithm(self):
        from design_patterns.behavioral.template_method import CSVDataMiner

        miner = CSVDataMiner()
        data = miner.mine("test.csv")
        assert len(data) == 2


class TestChainOfResponsibility:
    def test_chain_passes_to_next(self):
        from design_patterns.behavioral.chain_of_responsibility import (
            MonkeyHandler,
            SquirrelHandler,
        )

        monkey = MonkeyHandler()
        squirrel = SquirrelHandler()
        monkey.set_next(squirrel)

        result = monkey.handle("Nut")
        assert "Squirrel" in result


class TestIterator:
    def test_iterator_traverses_collection(self):
        from design_patterns.behavioral.iterator import WordsCollection

        collection = WordsCollection()
        collection.add("Hello")
        collection.add("World")

        items = list(collection)
        assert len(items) == 2


class TestMediator:
    def test_mediator_coordinates_components(self):
        from design_patterns.behavioral.mediator import (
            ComponentA,
            ComponentB,
            ConcreteMediator,
        )

        a = ComponentA()
        b = ComponentB()
        mediator = ConcreteMediator(a, b)

        a.do_something()


class TestMemento:
    def test_memento_saves_and_restores_state(self):
        from design_patterns.behavioral.memento import Caretaker, TextEditor

        editor = TextEditor()
        caretaker = Caretaker(editor)

        editor.type("Hello")
        caretaker.backup()

        editor.type(" World")
        assert editor.content == "Hello World"

        caretaker.undo()
        assert editor.content == "Hello"
