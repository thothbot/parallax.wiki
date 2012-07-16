Let's do few easy steps to create the first 3D Scene.

## Create new GWT web application project

**Project name:** `getting_started`

**Package:** `com.example.myproject`

Use the latest Google Web Toolkit SDK. In this example used GWT 2.4.0.

Import Parallax library to your new project.

In the package `com.example.myproject` create GWT configuration file: `Myproject.gwt.xml`
with the following content:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<module rename-to="example">
  <!-- Inherit the some stuff. -->
  <inherits name='com.google.gwt.user.User'/>
  <inherits name="thothbot.parallax.core.Core"/>

  <!-- Specify the app entry point class. -->
  <entry-point class='com.example.myproject.client.Myproject'/>

  <source path='client'/>
</module>
```

Lets create our Entry-point class `Myproject.java` in the package `com.example.myproject.client`

```java
package com.example.myproject.client;

import com.google.gwt.core.client.EntryPoint;
import com.google.gwt.user.client.ui.Label;
import com.google.gwt.user.client.ui.RootLayoutPanel;

public class Myproject implements EntryPoint {

   @Override
   public void onModuleLoad() {
      // TODO Auto-generated method stub
      RootLayoutPanel.get().add(new Label("Its worked"));
   }
}
```

Ok, then in the folder `war` put the file `index.html` with the following content:

```html
<!doctype html>
<html>
  <head>
    <meta http-equiv="content-type" content="text/html; charset=UTF-8">
    <title>My project</title>
    <script type="text/javascript" language="javascript" src="example/example.nocache.js"></script>
  </head>

  <body />
</html>
```
Then you need to configure `war/WEB-INF/web.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<web-app xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
xmlns="http://java.sun.com/xml/ns/javaee"
xmlns:web="http://java.sun.com/xml/ns/javaee/web-app_2_5.xsd"
xsi:schemaLocation="http://java.sun.com/xml/ns/javaee
http://java.sun.com/xml/ns/javaee/web-app_2_5.xsd" version="2.5">

  <!-- Default page to serve -->
  <welcome-file-list>
    <welcome-file>index.html</welcome-file>
  </welcome-file-list>
  
</web-app>
```

Then for testing run the application and open the URL `http://127.0.0.1:8888/index.html?gwt.codesvr=127.0.0.1:9997`. 

You should see **Its worked** in the browser window.

## Create Rendering Scene

Add the following code in the class `Myproject.java`:

```java
class MyScene extends RenderingScene {

   @Override
   protected void loadCamera() {
       // Sets up default camera for the Renderer	
   }

   @Override
   protected void onStop() {
       // Called immediately after the rendering is stopped.		
   }

   @Override
   protected void onStart() {
       // Called before the rendering starts. The Scene should be defined here.	
   }	
}
```

Ok, lets create a default camera which the renderer will use in rendering.

```java
   @Override
   protected void loadCamera() {
       // Loads default camera for the Renderer
       setCamera(
          new PerspectiveCamera(
             70, // field of view
             getRenderer().getCanvas().getAspectRation(), // aspect ratio 
             1, // near
             1000 // far 
          ));
   }
```

The first parameter passed determines how wide the field of view is. The second parameter is the aspect ratio which is calculated by dividing the viewing area's width by its height. The third and fourth parameters specify cut-off points for objects in the camera's view. If an object's distance from the camera does not fall in the range between NEAR and FAR then that object is not rendered. 

We will not use `onStop()` method so lets keep it blank.

Then we should set up the Scene in the `onStart()` method. Lets create a red wireframe cube that is 200 units wide, tall and deep, adds the Mesh basic material, and adds it to the scene.

```java
class MyScene extends RenderingScene {

   private Mesh mesh;	
/* .... skipped .... */
   @Override
   protected void onStart() {
      // Called before the rendering starts. The Scene should be defined here.
      getCamera().getPosition().setZ(400);
      getScene().addChild(getCamera());

      Cube geometry = new Cube( 200, 200, 200 );

      MeshBasicMaterial.MeshBasicMaterialOptions options = new MeshBasicMaterial.MeshBasicMaterialOptions();
      options.color = new Color3f(0xFF0000);
      options.wireframe = true;
      MeshBasicMaterial material = new MeshBasicMaterial(options);

      this.mesh = new Mesh(geometry, material);
      getScene().addChild(mesh);
   }		
}
```

The first line sets the camera's Z coordinates. Then we created material, mesh object and added it into scene.

Ok, lets animate the cube. Add method `onUpdate(double duration)` to the `MyScene` class as the following:

```java
@Override
protected void onUpdate(double duration) {
   this.mesh.getRotation().setX(this.mesh.getRotation().getX() + 0.005f);
   this.mesh.getRotation().setY(this.mesh.getRotation().getY() + 0.01f);

   super.onUpdate(duration);
}
```

The method `super.onUpdate(duration)` must be called always when you override the `onUpdate(duration)` method.

##Adding RenderingPanel widget

And the final action is to add `RenderingPanel` widget to the `Myproject.java` class and connect it with the `MyScene` class. Just add the following code to the `onModuleLoad()` method:

```java
@Override
public void onModuleLoad() {
   RenderPanelAttributes att = new RenderPanelAttributes();
   att.clearColor         = 0x111111; // Background color
   att.clearAlpha         = 1.0f;     // Background color transparency
		
   final RenderingPanel renderingPanel = new RenderingPanel(att);
   renderingPanel.setRenderingScene(new MyScene());
   renderingPanel.addAnimationReadyEventHandler(new RenderingReadyHandler() {
			
   @Override
   public void onAnimationReady(RenderingReadyEvent event) {
	renderingPanel.getRenderingScene().start();
   } });
  
   RootLayoutPanel.get().add(renderingPanel);
}
```

That's it! Lets start the project and see what we have. You should see something like this

![Wireframe cube](http://thothbot.github.com/parallax/wiki/getting_started/wireframe_cube.gif)

**Please note: rendering in GWT development mode will be a little bit slow. You should compile the project to have good frame rate.**!

[Download Eclipse project](http://thothbot.github.com/parallax/wiki/getting_started/Eclipse_wireframe_cube.zip)