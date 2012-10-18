This is the basic widget which manages WebGLRenderer and Canvas3d.

The constructor is very simple

```java
RenderingPanel renderingPanel = new RenderingPanel();
```

Then you should set the widget to the parent widget, root-element or page div-element.

Next example shows how to set the widget to the parent widget. In this example Parent widget *should implement* `RequiresResize` interface

```java
RenderingPanel renderingPanel = new RenderingPanel();
examplePanel.setWidget(renderingPanel);
```

In the next example widget is used in the page root-element. `RootLayoutPanel` implements `RequiresResize`

```java
RenderingPanel renderingPanel = new RenderingPanel();
RootLayoutPanel.get().add(renderingPanel);
```

If you want to use widget in the page div-element you should do the following:

```java
final RenderingPanel renderingPanel = new RenderingPanel();
// Puts widget there <div id="animation"></div> in the .html page
RootPanel.get("animation").add(renderingPanel);

// Handle page resize
Window.addResizeHandler(new ResizeHandler() {
     @Override
     public void onResize(ResizeEvent event) 
     {
          renderingPanel.onResize();
     }
});

// But it is better to use scheduler
Window.addResizeHandler(new ResizeHandler() {
    @Override
    public void onResize(ResizeEvent event) 
    {
         Scheduler.get().scheduleDeferred(new Scheduler.ScheduledCommand() {
	     @Override
	     public void execute() 
	     {
	         renderingPanel.onResize();
	     }
	});
    }
});

```