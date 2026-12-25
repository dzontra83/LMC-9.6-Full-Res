/** X96_471: a 50 MP frame as the picture of one of GCam's stills. acquire.next150 hands the frame itself to the photo and closes it, so closing this does nothing. */
public final class X96Still471 extends prt {
    X96Still471(png p) { super(p); }
    @Override public void close() { }
}
