import com.comsol.model.Model;

/**
 * Partial geometry-construction helper adapted from the existing core-wall builder.
 * Requires an existing core component, geom geometry, wp work plane,
 * heat-pipe position features hp1 through hp60, and outer-radius parameter rhp.
 * Adds annular cross-section features only. No build, mesh, physics, solve or save.
 */
public final class CorePipeWallGeometry {
    public static void addPipeWallRings(Model m) {
        var c = m.component("core");
        var g = c.geom("geom");
        m.param().set("wall_thickness", "0.4[mm]");
        var wp = g.feature("wp").geom();
        for(int id=1;id<=60;id++){
        String[] position=wp.feature("hp"+id).getStringArray("pos");String outer="wallOuter"+id,inner="wallInner"+id,ring="pipeRing"+id;
        wp.create(outer,"Circle");wp.feature(outer).set("r","rhp");wp.feature(outer).set("pos",position);
        wp.create(inner,"Circle");wp.feature(inner).set("r","rhp-wall_thickness");wp.feature(inner).set("pos",position);
        wp.create(ring,"Difference");wp.feature(ring).selection("input").set(outer);wp.feature(ring).selection("input2").set(inner);wp.feature(ring).set("selresult",true);
        }
    }
}
